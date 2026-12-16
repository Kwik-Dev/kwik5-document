---
title: Book Server
weight: 3
aliases:
  - "/advanced/bookstore/server/"
translation: pending
translation_note: English body; Japanese pending
---

## Preparation

After you publish the book projects, the bookshop folder is packed by the CLI:

```bash
kwik bookserver pack bookFree bookOne
```

`pack_assets` walks `Solar2D/App/<book>/assets/` and writes, per book:

* `bookshop/<book>/assets.json` — `{ "<assetDir>": [ { "<page>": {date, size} }, … ] }`, the shape
  `downloadManager.saveDownloadablesAsJson()` decodes; `date` and `size` are the archive's mtime and
  byte size, which is what `isUpdateAvailable()` compares against what the device has installed;
* `bookshop/<book>/<assetDir>/<page>.zip` — one archive per page folder, **rooted at `<page>/`**,
  because the runtime extracts it into `Application Support/<book>/<assetDir>/` and then moves
  `<page>` up one level;
* `bookshop/<book>/bg.png` — the online thumbnail (`images/page1/bg@4x.png`).

It takes the books from the command line, or none to pack every app with an `assets/` folder, and
`--server <dir>` writes somewhere other than `<project>/BookServer/bookshop`.

This replaces the Solar2D app the template shipped (`BookServer/compress_assets/main.lua`), which
shelled out to a generated `.command` and so needed the Simulator and a shell. The packer is part of
the CLI now — one copy, never two — and the samples no longer carry it.

The result is one folder per book:

```
BookServer/bookshop/bookFree
  assets.json            { "<assetDir>": [ { "<page>": {date,size} }, … ] }
  bg.png                 the online thumbnail
  images/page1.zip  page2.zip  page4.zip
  audios/long.zip  short.zip  sync.zip
BookServer/bookshop/bookOne
  assets.json  bg.png  images/page1.zip  page2.zip  audios/…
```

`kwik bookserver pack bookFree bookOne` writes exactly that tree, and it is how this
sample's `bookshop/` was produced. Serve it with anything:

```bash
kwik bookserver pack bookFree bookOne
python3 -m http.server 8080 --directory BookServer
curl -s http://localhost:8080/bookshop/bookFree/assets.json
```


Notice: for a bookstore with multiple languages where Use Online Image is true, the thumbnail is
requested with the lang ID appended to the book folder, for instance

* http://localhost:8080/bookshop/bookFreeen/bg.png

    This sample has no language versions (`versions = {}`), so nothing is appended. With versions,
    BookServer needs one folder per language and the script lists each of them:

    ```lua
    local onLineImages = {
        {project = "bookFree", serverFolder = "bookFreeen", image = "assets/images/page1/bg@4x.png"},
        {project = "bookFree", serverFolder = "bookFreejp", image = "assets/images/page1/bg@4x.png"},
        {project = "bookOne",  serverFolder = "bookOneen",  image = "assets/images/page1/bg@4x.png"},
        {project = "bookOne",  serverFolder = "bookOnejp",  image = "assets/images/page1/bg@4x.png"},
    }
    ```

    See [Book Versions]({{% relref "versions.md" %}}) for the model side.

---
## http-server

Please prepare a http-server and put the contents of BookServer folder.

http-server

```
cd BookServer
http-server

  http://127.0.0.1:8080
  Hit CTRL-C to stop the server
```

* http://localhost:8080/bookshop/bookFree/assets.json

    The URL in App/bookstore.lua must match the folder `setServerFolder()` names:

   ```lua
    -- App/bookstore.lua
    model.URL = "http://localhost:8080/bookshop/"
    ```

    The store fetches `<URL><book>/assets.json` at startup, so with the server down the console
    shows one failed request per book (`error in fetchAssets`) and the embedded books still open.

----
## A private bookshop: per-book origin and credentials

`model.URL` is one base for every book, and with it alone the store sends no request headers at
all — so every bookshop has to be world-readable. That makes `productNames` and the IAP flow
cosmetic for a paid book: whoever reads the URL out of `assets.json` can fetch the zip.

A book may therefore point at its own server and bring its own credentials (issue #61):

```lua
-- App/bookstore.lua
model.books.bookOne = {
  name = "bookOne",
  -- … titles, isFree, isOnlineImg, productNames …

  -- this book's bookshop; falls back to model.URL
  url     = "https://media.example.com/bookshop/",

  -- static headers, for a token that cannot expire (a shipped one is not a secret)
  headers = { Authorization = "Bearer …" },

  -- or a provider, called for every fetch, so the token can be short-lived
  auth    = function(book)
    return { Authorization = "Bearer " .. mint(book) }
  end,
}
```

* `url` moves that book's `assets.json`, **every** `<assetDir>/<page>.zip` and the online thumbnail
  `<url><book><version>/bg.png`. All three or none: a book cannot half-move.
* `headers` and `auth` are sent with each of those requests. `auth` wins key by key, because it is
  the one that can be fresh; returning `nil` means a plain GET. It runs once per request, so the
  token is exactly as long-lived as you mint it.
* A `403` is retried **once** after `auth()` is called again — an expired token is the common case,
  not an error. A `401` is not retried. Either way that book fails with a message the dialog shows,
  and it stays *unreachable* rather than becoming "not purchased"; the other books in the same
  pass are unaffected, so a mixed library (one public book, one gated) downloads both.
* With neither field set the store fetches `<model.URL><book>/…` with no headers, exactly as the
  samples do — nothing to change in an existing project.

The server is yours; the store only sends what the hook returns. The Journey Store's
`POST /v1/entitlement/…` route is one shape (it keeps its R2 bucket unaddressable and mints a
short-lived token per request), and a Worker in front of a private R2 bucket is enough to try it:
answer `401` when no `Authorization` arrives, `403` when the token is rejected or expired, `404`
when the object really is missing, and stream the object otherwise.

> A token cannot travel in the query string. The store already appends its own cache-buster
> (`?a=<os.time()>` for the manifest and the zips, `?time=<os.time()>` for the thumbnail), so a
> `?t=<token>` in `url` would be mangled into a second `?`. The credential has to be a header —
> which is what `headers`/`auth` are for.

### Where the bookshop lives — Cloudflare R2

The samples serve `BookServer/bookshop/` with `python3 -m http.server`. A deployment serves the
same tree from **Cloudflare R2**, and that is the option this section describes: it is what a paid
bookshop needs, because the bucket stays private and a **Cloudflare Worker** in front of it is what
checks the `Authorization` header this store sends.

Two buckets, one per environment, storage class Standard:

| bucket | for | lifecycle |
| --- | --- | --- |
| `bookshop` | production | no expiry rule |
| `bookshop-sandbox` | the test bed, and anything not shipped yet | no expiry rule |

Create them once per account:

```bash
npx wrangler r2 bucket create bookshop-sandbox   # needs Workers R2 Storage: Edit
npx wrangler r2 bucket create bookshop
```

Or the same in the dashboard, **R2 → Create bucket**. Bookstore content is **inventory, not
artifacts**: nothing from a book belongs in the render buckets `kwik` / `kwik-sandbox`, whose `art/`
objects expire after 30 days by design. Do not put a lifecycle rule on either bookshop bucket — a
book that expires is a book a customer can no longer download. Delete with an explicit wipe, never a
cron.

#### The object key is the request path

The Worker strips the leading slash and reads that key, so the URL the store already builds and the
bucket layout are the same thing:

```
GET /bookshop/bookOne/assets.json       -> bookshop/bookOne/assets.json
GET /bookshop/bookOne/images/page1.zip  -> bookshop/bookOne/images/page1.zip
GET /bookshop/bookOne/bg.png            -> bookshop/bookOne/bg.png
```

Upload the tree `kwik bookserver pack` produced, keeping that layout:

```bash
cd BookServer
for f in $(find bookshop -type f); do
  npx wrangler r2 object put "bookshop-sandbox/$f" --file "$f" --remote
done
```

#### The Worker answers four statuses

```toml
# wrangler.toml
[[r2_buckets]]
binding = "BOOKS"
bucket_name = "bookshop-sandbox"    # bookshop in production
```

| request | answer | what the store does |
| --- | --- | --- |
| no `Authorization` header | **401** | no retry; the book reads as *unreachable*, never as "not purchased", and the dialog shows the message |
| token rejected or expired | **403** | calls `auth()` again and retries **exactly once** |
| the object really is missing | **404** | fails that book only, never confused with 403 |
| valid token | **200** | streams the object, `content-type` from the extension |

```bash
openssl rand -hex 32 > .deploy-secret    # the secret the Worker verifies tokens against
npx wrangler secret put AUTH_SECRET      # paste that value; it is never in wrangler.toml or the app
npx wrangler deploy                      # -> https://<worker>.<account>.workers.dev
```

`openssl rand -hex 32` writes 64 hex characters and nothing else into that file:

```console
$ cat .deploy-secret
4f3a9c1e77b2d0a5c8e61f04d9b73a2c5e08f1d6b4a97c3e2f5d81b0a6c4e93f
```

That string **is** `AUTH_SECRET` — the filename is only where this checkout keeps it, and it holds the
bare value, not `AUTH_SECRET=…`. A secret you already have goes in the same way:
`printf '%s' '<your value>' > .deploy-secret`.

`wrangler secret put` takes the **name**, and asks for the value separately — wrangler's own help
calls `key` *"the variable name to be accessible in the Worker"*. So the `AUTH_SECRET` in the command
is the key, not the secret: the Worker reads it as `env.AUTH_SECRET`. The value is pasted at the hidden
prompt, or piped; both set the same thing:

```bash
npx wrangler secret put AUTH_SECRET                                        # paste at "Enter a secret value:"
printf '%s' "$(cat .deploy-secret)" | npx wrangler secret put AUTH_SECRET   # or feed the file in
```

Nothing has to exist beforehand for the name to work: no shell variable, no `AUTH_SECRET=` line.

The local `wrangler dev` secret (`.dev.vars`, git-ignored) is a **different** value on purpose: a
token minted from one does not verify against the other. `.dev.vars` is the file that names the key
(`AUTH_SECRET=<value>`); `.deploy-secret` is the value alone. Neither is read by the Worker at
runtime — Cloudflare holds its own copy and injects `env.AUTH_SECRET`.

> Selling the books through the App Store or Google Play adds one more piece — a server that verifies
> the store's transaction and mints the token: [Store Purchases, Verified]({{% relref "paid_iap.md" %}}).

Then point the paid book at it. `url` is the **prefix** — the store appends `<book><version>/`:

```lua
model.books.bookOne = {
  url  = "https://kwik-bookshop.<account>.workers.dev/bookshop/",
  auth = function(book) return { Authorization = "Bearer " .. mint(book) } end,
}
```

> Solar2D has no HMAC-SHA256, so the app cannot mint a signed token by itself: either `auth()`
> fetches one from your own endpoint, or `headers` carries a static token that never expires.

A complete implementation of everything above — Worker, HS256 check, `mint.mjs`, `upload.sh`,
`wipe-bucket.sh`, `check-contract.sh` and the 401/403/404/200 assertions — is
[`kwik5-sample-bookstore/cloudflare/`](https://github.com/Kwik-Dev/kwik5-sample-bookstore/tree/main/cloudflare).
Its README carries the same table plus the create/verify commands
(`wrangler r2 bucket list`, `wrangler r2 bucket lifecycle list <bucket>`).

----
## Update an asset

Repack the book — the manifest's `date` / `size` are what tell an installed copy that a newer
version is on the server:

```bash
kwik bookserver pack bookOne
```

The store then shows the book as `update` (`statusOf` → `update`), and a download replaces the
installed `Application Support/bookOne/` tree. There is no per-asset update entry point any more:
the old `compress_assets` app had `command.updateAsset`, and the CLI's packer rewrites the whole
book, which is idempotent and cheaper than tracking which page moved.

---
## Assets folder

* Spritesheet
* Word audio
* Video
    * use pngs
* Particles
* Web View



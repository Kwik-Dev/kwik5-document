---
title: Book Server
weight: 3
---

## Preparation

After published your Book's projects, you can use compress_assets/main.lua

* **BookServer/compress_assets/main.lua**

    the script makes json and zip files into `BookServer/bookshop/`

`BookServer/compress_assets/main.lua` in this sample:

```lua
local command = require("compress_assets")

command.setServerFolder("bookshop", "BookServer")

-- the name of the Kwik project and the folder it is served from
--
local books = {
    {project = "bookFree", serverFolder = "bookFree"},
    {project = "bookOne",  serverFolder = "bookOne"},
}

-- Use Online Images needs an image file; it is copied to
-- bookshop/<serverFolder>/bg.png, which is the path the store requests
--
local onLineImages = {
    {project = "bookFree", serverFolder = "bookFree", image = "assets/images/page1/bg@4x.png"},
    {project = "bookOne",  serverFolder = "bookOne",  image = "assets/images/page1/bg@4x.png"},
}
```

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

`BookServer/pack_assets.py` writes exactly that tree without the Simulator, which is how this
sample's `bookshop/` was produced:

```bash
python3 BookServer/pack_assets.py bookFree bookOne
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

    See [Book Versions]({{< relref "versions.md" >}}) for the model side.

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

### Where the bookshop lives

The samples serve `BookServer/bookshop/` with `python3 -m http.server`; a deployment serves the same
tree from a private bucket. In Kwik Cloud's account that is R2, and it is deliberately **not** the
render buckets:

| bucket | for |
| --- | --- |
| `bookshop` | production |
| `bookshop-sandbox` | the test bed, and anything not shipped yet |

The object key is the request path minus its leading slash, so the URLs above and the bucket layout
are the same thing:

```
GET /bookshop/bookOne/assets.json       -> bookshop/bookOne/assets.json
GET /bookshop/bookOne/images/page1.zip  -> bookshop/bookOne/images/page1.zip
GET /bookshop/bookOne/bg.png            -> bookshop/bookOne/bg.png
```

Books are **inventory, not artifacts**: nothing from a book belongs in `kwik` / `kwik-sandbox`,
whose `art/` objects expire after 30 days by design. Neither bookshop bucket has a lifecycle rule,
and both are private — a Worker in front of them is the only way in, and it is what checks the
`Authorization` header this store sends. `kwik5-cloud/bookshop-testbed` is a working one (Worker,
`mint.mjs`, `upload.sh`, `check-contract.sh`, and a README with the 401/403/404/200 table).

----
## Update an asset

compress_assets/main.lua has command.updateAsset function

```lua
--
-- update page1, videos
--
local project      = "bookOne"
local serverFolder = "bookOne"
local page         = 1
local type         = "images"

--   command.updateAsset(project, serverFolder, page, type)

--[[
    "audios"
    "read2me"
    "PNGs"
    "sprites"
    "particles"
    "WWW"
    "thumbnails"
    "images"
    "shared"
]]
```

---
## Assets folder

* Spritesheet
* Word audio
* Video
    * use pngs
* Particles
* Web View



---
title: Steps
weight: 2
aliases:
  - "/advanced/bookstore/steps/"
translation: pending
translation_note: English body; Japanese pending
---

Ten steps from `kwik new` to a store that renders, downloads and switches books. Each one names the
page below or beside it that shows the file in full.

1. **Make the project.** `kwik new kwik5-sample-bookstore`, then `kwik install` so
   `Solar2D/lua_modules/kwiksher/` matches the CLI's plugin (`Solar2D/lua_modules` is gitignored — the
   plugin is installed, never vendored).
2. **Draw the TOC pages.** `Photoshop/bookTOC/library.psd` (the grid and the per-book plates) and
   `dialog.psd`. Name every plate the store has to find after its book: `bookFreeIcon`,
   `bookOneIcon` — the `{{bookName}}Icon` placeholder, expanded once per book.
3. **Draw the books.** One folder per book app — `Photoshop/bookFree/page1.psd` … `bookOne/page2.psd`,
   each with a `bg` and whatever the page needs; `Photoshop/bookTOC/textLabels.psd` holds the words as
   plates, `page_custscene.psd` the cut scene's scrim / spinner / loading text, and `libraryFilter.psd`
   the filter bar.
4. **Author the plate-only PSDs from a list, and cut them.** The three PSDs in step 3 that no draft
   had are built from a YAML layer list instead of by hand:

   ```bash
   kwik script run create_layered_psd Photoshop/bookTOC/libraryFilter/page.layers.yaml \
                                   Photoshop/bookTOC/libraryFilter.psd
   python3 Scripts/cut_plates.py Photoshop/bookTOC/png \
                                 Solar2D/App/bookTOC/assets/images/textLabels
   python3 Scripts/library_filter_layers.py      # the filter bar: images + its 5 layer files
   ```

   Text layers must pass `padding_x`/`padding_y: 0` and `line_height: 1.0`, or the rasteriser shrinks
   the words to about 13 px inside a 56 px plate.
5. **Fill the model.** `Solar2D/App/bookstore.lua` requires `components.bookstore.index` **first** (it
   writes its own example config onto the shared model) and then sets `TOC`, `LIBRARY_PAGES`,
   `DIALOG_PAGES`, `URL` and one `model.books` entry per book. The lookup key is `""` here, because
   this project is single-language and `env.lang` is empty.
6. **Point the app at it.** `Solar2D/main.lua`: `env.book = "bookTOC"`, `env.page = "library"`,
   `env.lang = ""`; under `env.mode == "development"` set `env.props.scale = 2` and
   `httpServer = true`. Pages compose into 1920×1280 PSD pixels, so `scale = 1` draws the whole page
   at half size in the middle of the window and reads as a blank page.
7. **Write the glue** — the part the plugin does not ship (`components/bookstore/**` is bytecode):

   | file | what it does |
   | --- | --- |
   | `App/bookstoreStatus.lua` | `statusOf` / `statusLine` / `booleans` / `pending` / `downloadAll`, and `reconcile` so a fetched book reads as `saved` |
   | `App/bookstoreFilter.lua` | the library's All / Downloaded / Not purchased filter, applied to the page's own book layers |
   | `App/bookstoreScroll.lua` | a scroll view over a list of existing objects (the table's rows, the library grid) |
   | `App/bookstoreNav.lua` | `open(book)`: cut scene, then the store's own switch event with `appName` **and** `gotoPage` |
   | `components/{table,cutscene}/page/*.lua` | the table view and the open-a-book screen, every cell a pre-rendered image |

8. **Pack and serve the bookshop.**
   `kwik bookserver pack bookFree bookOne` writes `BookServer/bookshop/<book>/…`; every zip must be
   rooted at its page (`page1/bg.png`), or the runtime cannot move the assets into
   `Application Support/<book>/`. Where it is served from depends on whether the shop sells anything.

   **A free, world-readable shop** — `model.URL` must end in `/bookshop/`:

   ```bash
   python3 -m http.server 8080 --directory BookServer
   ```

   **A shop that sells paid books** needs a second origin and credentials, because with `model.URL`
   alone the store sends no headers at all and `productNames` is cosmetic: whoever reads the URL out
   of `assets.json` fetches the zip. The recommended host is **Cloudflare R2 with a Worker in front**
   — the bucket stays private, and the Worker is what checks the token the book's `auth` hook sends.

   ```bash
   # 1. the buckets, once per account (needs Workers R2 Storage: Edit, or R2 → Create bucket)
   npx wrangler r2 bucket create bookshop-sandbox      # `bookshop` for production

   # 2. upload the packed tree — the object key is the request path minus its leading slash
   cd BookServer
   for f in $(find bookshop -type f); do
     npx wrangler r2 object put "bookshop-sandbox/$f" --file "$f" --remote
   done
   cd ..

   # 3. the Worker: [[r2_buckets]] binding BOOKS -> bookshop-sandbox, plus the key it verifies
   openssl rand -hex 32 > .deploy-secret               # the secret itself; never commit or echo it
   npx wrangler secret put AUTH_SECRET                 # paste that value at the prompt
   npx wrangler deploy                                 # -> https://<worker>.<account>.workers.dev
   ```

   ```lua
   -- 4. App/bookstore.lua — `url` is the PREFIX; the store appends <book><version>/
   model.books.bookOne = {
     url  = "https://kwik-bookshop.<account>.workers.dev/bookshop/",
     auth = function(book) return { Authorization = "Bearer " .. mint(book) } end,
   }
   ```

   The Worker answers **401** with no `Authorization` header (no retry — that book reads as
   *unreachable*, never as "not purchased"), **403** for a rejected or expired token (the store calls
   `auth()` again and retries **exactly once**), **404** for an object that is really missing, and
   **200** otherwise. Put no lifecycle rule on the bucket: a book that expires is one a customer can
   no longer download. Solar2D has no HMAC-SHA256, so `auth()` has to fetch its token from your own
   endpoint — or `headers` carries a static one.

   The full contract, the bucket layout and a working Worker live in the sample:
   `kwik5-sample-bookstore/cloudflare/` — the Worker, `mint.mjs`, `upload.sh`, `wipe-bucket.sh` and
   `check-contract.sh`, with its own README. The reference is
   [Book Server]({{% relref "server.md" %}}) → *A private bookshop*.
9. **Run it.** `kwik run` → `MainMap.ThumbnailDisplayed`, both covers, the status line; tap a cover for
   the purchase dialog, tap the status line for the table, tap a row's name for the cut scene. If the
   window is the wrong shape or crops the page, install the 960×640 skin:
   `kwik script run --script Scripts/editor_skin.py editor_skin`.
10. **Verify before shipping.** `kwik book list`, `kwik asset check` for `bookTOC` and every book,
    `kwik run` with no Lua error, and one download end to end: `downloadAll` →
    `bookFree/copyright.txt` → the status line flips to `saved`. A gated book adds two checks of its
    own: an `expired` token answers `403` once and then downloads, and removing the `Authorization`
    header answers `401` with **no** retry. Clear the sandbox first (see *Solar2D simulator* below) or
    the book looks already current.

The versioned store — one library and dialog per language, one book app per book *and* language — is
the same ten steps with the `en` / `jp` lookup instead of `""`:
[Book Versions]({{% relref "versions.md" %}}).

---
## Project folders

* Photoshop — the PSD sources; one folder per book, one PSD per page (`bookTOC`, `bookFree`, `bookOne`)

  - bookTOC
    * library.psd
        * bg, rect3 … rect12 (the library grid)
        * filterBar, filterOn, filterAll, filterDownloaded, filterNotPurchased (the library's
          filter bar — assembled from `libraryFilter.psd`, see below)
        * bookFreeIcon, bookOneIcon (one per book — the `{{bookName}}Icon` placeholder, expanded)
        * bookOneLabel
        * downloadBtn
        * savedBtn
        * savingTxt
        * purchaseBtn
        * restoreBtn
    * dialog.psd
        * bg
        * bookFreeIcon, bookOneIcon
        * downloadBtn
        * savedBtn
        * savingTxt
        * purchaseBtn
        * infoTxt
        * hideOverlayBtn
  - bookTOC (continued)
    - textLabels.psd      the words as plates (used by the library and the cut scene)
    - page_custscene.psd  scrim / spinner / loading text for the open-a-book screen
  - bookFree
    - page1.psd
    - page2.psd
    - page4.psd
    - canvas.psd
  - bookOne
    - page1.psd
    - page2.psd

* Solar2D

  * main.lua — the book the app starts on, and its first page

    ```lua
    env.book = "bookTOC"
    env.page = "library"
    ```

  * App/bookTOC/index.lua — the TOC book's scene list

    ```lua
    local scenes = {
      "library",
      "dialog",
    }
    return scenes
    ```

    In Kwik 5 a page is `App/<book>/<page>.lua` at the book root; the layer files and the
    `page/` adapter stay under `App/<book>/components/<page>/`. The runtime still accepts the
    older `components/<page>/index.lua` as a fallback, which is the shape the draft used.

  * App/bookstore.lua — the store's model (not `components/bookstore/model.lua`)

    Host URL of yours if you set up your own server. It is fetched as
    `<URL><book>/assets.json`, so it must stay a string.

    ```lua
    require("components.bookstore.index") -- the plugin's example config, loaded first
    local model = require("kwiksher.kwik").model

    model.URL = "http://localhost:8080/bookshop/"
    model.TOC = "bookTOC"
    model.LIBRARY_PAGES = { en = "components.library", [""] = "components.library" }
    model.DIALOG_PAGES = { en = "components.dialog", [""] = "components.dialog" }
    ```

    books model — one entry per book the store lists. `versions = {}` means a single
    version with no language variants; the storefront then looks up `<book>Icon` and
    `<book>_<lang>` in the page's scene group. `isOnlineImg` makes the icon come from the server,
    `isDownloadable` marks the book as an asset download.

    ```lua
    model.books = {
      bookFree = {
        name           = "bookFree",
        versions       = {},
        titles         = { en = "Book Free", [""] = "Book Free" },
        descriptions   = { en = "The free book", [""] = "The free book" },
        isFree         = true,
        isOnlineImg    = true,
        isDownloadable = true,
        image          = "App/bookFree/assets/images/page1/bg.png",
        productNames   = { apple = "bookFree", google = "bookFree", amazon = "bookFree" },
      },
      bookOne = {
        name           = "bookOne",
        versions       = {},
        titles         = { en = "Book One", [""] = "Book One" },
        descriptions   = { en = "The paid book", [""] = "The paid book" },
        isFree         = false,
        isOnlineImg    = true,
        isDownloadable = true,
        image          = "App/bookOne/assets/images/page1/bg.png",
        productNames   = { apple = "bookOne", google = "bookOne", amazon = "bookOne" },
      },
    }
    ```

* BookServer
  * (the packer — `BookServer/compress_assets/` in the template, now `kwik bookserver pack`)

     compress and copy each assets of books to the BookServer/bookshop folder with assets.json

     edit the book table and run it with Solar2D simulator

     ```lua
     local books = {
      {project = "bookFree", serverFolder = "bookFree"},
          {project = "bookOne", serverFolder = "bookOne"},
      }

      local onLineImages = {
        {project = "bookFree", serverFolder = "bookFree", image = "assets/images/page1/bg@4x.png"},
        {project = "bookOne", serverFolder = "bookOne", image = "assets/images/page1/bg@4x.png"},
      }
    ```


  - bookshop folder — one directory per book, holding the zips and the manifest the store fetches

    ```
    BookServer/bookshop/bookFree
      assets.json          { "<assetDir>": [ { "<page>": {date,size} }, … ] }
      bg.png               the online thumbnail (page1 bg@4x)
      images/page1.zip  page2.zip  page4.zip
      audios/long.zip  short.zip  sync.zip
    BookServer/bookshop/bookOne
      assets.json  bg.png  images/page1.zip  page2.zip  audios/…
    ```

    `kwik bookserver pack` writes that tree — the Solar2D app the template shipped
    did the same job with the Simulator — so a plain static server is enough:

    ```bash
    kwik bookserver pack bookFree bookOne
    python3 -m http.server 8080 --directory BookServer
    curl http://localhost:8080/bookshop/bookFree/assets.json
    ```

---
## Solar2D simulator

  menu > show sand box folder

  you need to clean the following  folders if you want to recover the initial state.
    * Application Support
    * Documents
    * TemporaryFiles

  For device build, you must set the valid product IDs from apple, google or amazon. For IAP Debug Mode, set the same name value to each filed.



### Debug mode

> IAP Badger https://github.com/happymongoose/iap_badger

When you test it with debug as **true** for App/bookstore.lua
,  you need to set the book names as its dummies for the productNames.

Don't use the official product names from apple, google or amazon. With official IDs, debug mode fails to return a book name and IAP not work correctly.

  ```lua
    productNames = {apple = "bookFree", google = "bookFree", amazon = "bookFree"},
  ```
---
## build.settings

### iOS
if you use **http** server instead of **https**, please set your domain in build.settings

NSExceptionDomains

https://docs.coronalabs.com/guide/hardware/appleATS/index.html


### Android

* config.lua needs google license key
* build.settings needs the permissions




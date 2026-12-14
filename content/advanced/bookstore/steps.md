---
title: Steps
weight: 2
---

Project folders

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
  * compress_assets/main.lua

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

    `BookServer/pack_assets.py` writes that tree from the command line (the Solar2D
    `compress_assets` app writes the same one), so a plain static server is enough:

    ```bash
    python3 BookServer/pack_assets.py bookFree bookOne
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




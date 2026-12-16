---
title: Bookstore
weight: 40
aliases:
  - "/advanced/bookstore/"
translation: pending
translation_note: English body; Japanese pending
---

Bookstore

The Bookstore module in Kwik handles multiple books in the App folder. Each book's assets can be downloaded from your server.

A bookshop that sells paid books needs its own origin and credentials, and in practice that means a
private bucket with a Worker in front of it — covered end to end in
[Book Server]({{% relref "server.md" %}}) → *A private bookshop*: Cloudflare R2 buckets, the
401/403/404/200 contract the store expects, and the `url` / `headers` / `auth` fields.


<img src="{{< ref-img "./img/kwik5-library-psd.png" >}}" width="800" class="popup-image">

The library page of `kwik5-sample-bookstore/Photoshop/bookTOC/library.psd` — the store this
section builds. (The 2024 screenshot that used to sit here was a mock-up with no PSD behind it.)

The same page in the running app, element by element (the numbers are the callouts in the legend
beside each figure):

<img src="{{< ref-img "./img/kwik5-library-elements.png" >}}" width="900" class="popup-image">

What the library page does today, against what a store needs:

- [x] **Book status** — in the store logic (`smc/bookstoreFSM.lua:87-127`): `isPurchased`
  (`IAP.getInventoryValue("unlock_" .. name)`, or `isFree`) and `isDownloaded`
  (`downloadManager.hasDownloaded`, i.e. `<book><version>/copyright.txt` in the app's Application
  Support folder), and the tap branches on them. The reader sees it as *which buttons the thumbnail
  has* (`view/thumbnailUtil.lua:70-82`), not as a label.
  The sample also shows it as a line: the library page carries a `statusTxt` layer
  (`dynamictext`), and `Solar2D/App/bookstoreStatus.lua` fills it from the same three calls —
  `statusOf(book, version)` → `saved | update | get | buy`, `statusLine()` → the text,
  `pending()` → the books paid for but not on the device:

  <img src="{{< ref-img "./img/kwik5-library-status.png" >}}" width="700" class="popup-image">

  The line is a *page layer*, not a runtime `display.newText()`: layers are drawn by the page's own
  machinery, and a text object created from the page adapter never appeared in the editor preview
  (rectangles did, text did not).

- [ ] **Online icon** — partial: `view/marker.lua` draws a red dot at the thumbnail's corner while
  `isUpdateAvailable(book)`; it is an *update available* badge, not an online/downloaded icon.
- [x] **Restore** — `restoreBtn` → `controller/command.lua` `CMD.restore` → `IAP.restorePurchases()`
  (iap_badger `iap.restore(false, …)`), then the thumbnails refresh.
- [x] **Restore & download all** — `restoreBtn` restores purchases on tap (the store binds it) and
  a **long tap** runs `status.downloadAll()`, which fetches every book that is paid for but not on
  the device yet, one at a time. The workaround is the reader's own path, replayed through the state
  machine, because the store has no queue (`isDownloadQueue()` is a stub):

  ```lua
  local fsm = require("components.bookstore.smc.bookstoreFSM").getInstance()
  fsm.smc:clickImage(book)            -- ThumbnailDisplayed -> DisplayingDialog
  fsm.smc:startDownload(book, version) -- BookPurchased      -> NetworkMap.Downloading
  fsm.smc:backThumbnail()            -- Downloaded         -> ThumbnailDisplayed
  ```

  `downloadManager.startDownload()` is never called directly: when it finishes,
  `onDownloadComplete` fires `onSuccess`, which exists only on `NetworkMap.Downloading`, and the
  store's `_default` raises `Undefined Transition` from any other state. Polling is on
  `fsm.smc:getState()` (the state belongs to the storeContext, not to the instance). Verified end to
  end against `BookServer`: `downloadable_bookFree.json 6` → `startDownload #downlodables 6` →
  `moveAsset` → `bookFree/copyright.txt` → the status line flips to `saved`.
  Three caveats from the same run: `NetworkMap.Downloading:Entry` calls `ctxt:startDownload()` with no
  book, so the console prints `Error smc:startDownload id is null` (harmless — the download was
  already started, but it is a plugin bug worth reporting); a book whose dialog cannot download
  (paid and unpurchased, or versioned where the version is picked in the dialog) stops the run
  instead of being forced; and the asset record such a download leaves behind has no sizes, which
  makes the book read as `update` for ever until `status.reconcile(book)` fills them in from the
  fetched copy in the sandbox's `tmp/` (see [TODO](#todo), *download all*).

- [x] **Book table view** — implemented in the sample: `App/bookTOC/table.lua` (page `table`,
  listed in `index.lua`) plus `components/table/page/statusTable.lua`. One row per book, the four
  states as columns — `Name / Free? / Purchased? / Downloadable? / Downloaded? / Update?` — filled
  from `status.booleans(book)`, with `< Library`, `Restore` (→ `IAP.restorePurchases()`) and
  `Download all` (→ `status.downloadAll()`). Open it by tapping the status line on the library page,
  or start on it with `env.page = "table"`.
  Every cell is an **image**, not a text object: the words are pre-rendered into
  `App/bookTOC/assets/images/table/<key>.png|@2x|@4x` and placed as `display.newImageRect`s laid out
  from the images' own widths. That is deliberate — a `display.newText()` created from a page
  component is constructed with the right string, position and alpha and still does not draw in the
  editor preview, while images do (the store draws its own thumbnails that way). A cell whose
  inventory is not up yet shows `?` (`status.booleans` returns `nil` for `purchased` when iap_badger
  has no inventory).
  One presentation caveat of the Simulator, not of the page: the stock editor skins are 960x590 and
  `scale = "adaptive"` fills the window, so 25 px are cropped off the top and the bottom of every
  page — which is where the library's status line and its `Restore` plate sit. The sample ships a
  960x640 skin instead (exactly the 480x320 page at scale 2):

  ```bash
  kwik script run --script Scripts/editor_skin.py editor_skin
  ```

  The two installed Kwik skins are also mislabeled — `kwikEditorLandscape` declares 590x960 and
  opens as a 960x590 *landscape* window (Solar2D rotates it, because `build.settings` asks for
  `landscapeRight`), while `kwikEditorLandscape960x590` declares 960x590 and opens as a 590x960
  *portrait* window that clips the page. The layout itself is the `table.psd` mock in
  [Components]({{% relref "components.md" %}}#tablepsd--designed-not-in-the-project), and in the
  running app each element with its legend:

  <img src="{{< ref-img "./img/kwik5-table-elements.png" >}}" width="900" class="popup-image">
- [x] **Scroll view** — `App/bookstoreScroll.lua` scrolls a *list of existing objects*: nothing is
  reparented and no names change, so the store still finds its own layers (`sceneGroup.bookFreeIcon`)
  and every tap listener stays on the object it was put on. The finger drags the page's `bg` layer,
  which is why a tap that starts on a row or a cover still taps while a drag that starts on empty
  page scrolls. Offsets clamp at both ends, and rows outside the window are hidden by visibility
  rather than masked — the editor preview has no stencil. The table's rows are laid out from the
  model (`ROW_FIRST + 30·n`) so the list grows with the books; with the sample's two books nothing
  overflows, and a temporary eight-row probe is what verified it. The plugin does ship a `scroll`
  layer class (`components/kwik/layer_scroll.lua`), but it is a `widget.newScrollView` whose content
  comes from the PSD group it was exported with, so rows built at runtime cannot go into it.
- [ ] **Portrait view for library** — not implemented, and deliberately out of scope for the sample:
  the pages are 1920x1280 landscape only.
- [x] **Library filter (All / Downloaded / NotPurchased)** — in the sample:
  `Photoshop/bookTOC/libraryFilter/page.layers.yaml` → `libraryFilter.psd` → the library's
  `filterBar`, `filterOn`, `filterAll`, `filterDownloaded`, `filterNotPurchased` layers, and
  `App/bookstoreFilter.lua` decides which books are shown. The store cannot be asked to filter: the
  state machine does carry the argument (`showThumbnail(filter)` → `createThumbnail(filter)` →
  `view/thumbnail.lua`'s `create(filter)`), but that view never reads it and it is bytecode. So the
  filter is applied to the page's own book layers (`<book>Icon`, `<book>Label`) through
  `status.statusOf` — the same call the status line uses: `update` counts as downloaded, and `buy`
  is the only "not purchased" state (`get` is bought, just not on the device). The mode lives in the
  module, so it survives leaving the library and coming back. See
  `docs/img/library-filter-{all,downloaded,notpurchased}.png` in the sample, and the three states
  side by side:

  <img src="{{< ref-img "./img/kwik5-filter-states.png" >}}" width="700" class="popup-image">

The PSDs behind these layers are the library and dialog files listed in
[Components]({{% relref "components.md" %}}#photoshop-files).

### App/bookstore.lua

> `bookignored` (an optional table) hides the given book names from the Kwik editor's book table.
> This project lists none — every book in `App/` is part of the sample.

The model lives in `App/bookstore.lua`; the plugin's own
`lua_modules/kwiksher/kwik/components/bookstore/` supplies the controller, view and base model, and
`Solar2D/components/store/` — which ships with the template — is a different thing entirely (the
simple-unlock IAP glue, not the bookstore). See
[Where the code lives]({{% relref "components.md" %}}#where-the-code-lives).
`components/bookstore/index.lua` is the plugin's example config and writes its URL, TOC and books
onto the shared model when it is required, so it is loaded **first** and the project's values are
set after it.

```lua
local M = {}
--
require("components.bookstore.index") -- the plugin's example config, loaded first
local pageCommand = require("kwiksher.kwik").pageCommand
local model = require("kwiksher.kwik").model
--
model.debug = false
-- fetched as <URL><book>/assets.json at startup; it must stay a string with this
-- plugin version (a nil URL is concatenated by downloadManager.init)
model.URL = "http://localhost:8080/bookshop/"
----------
model.TOC = "bookTOC"
-- "" is the single-language lookup (env.lang is empty in this project)
model.LIBRARY_PAGES = { en = "components.library", [""] = "components.library" }
model.DIALOG_PAGES = { en = "components.dialog", [""] = "components.dialog" }
--
model.name = "catalog01"
--
model.books = {
  bookFree = {
    name = "bookFree",
    versions = {},
    titles = { en = "Book Free", [""] = "Book Free" },
    descriptions = { en = "The free book", [""] = "The free book" },
    isFree = true,
    isOnlineImg = true,
    isDownloadable = true,
    image = "App/bookFree/assets/images/page1/bg.png",
    productNames = { apple = "bookFree", google = "bookFree", amazon = "bookFree" }
  },
  bookOne = {
    name = "bookOne",
    versions = {},
    titles = { en = "Book One", [""] = "Book One" },
    descriptions = { en = "The paid book", [""] = "The paid book" },
    isFree = false,
    isOnlineImg = true,
    isDownloadable = true,
    image = "App/bookOne/assets/images/page1/bg.png",
    productNames = { apple = "bookOne", google = "bookOne", amazon = "bookOne" }
  }
}
--
model.purchaseAlertMessages = { en = "Your purchase was successful", [""] = "Your purchase was successful" }
model.restoreAlertMessages = { en = "Your items are being restored", [""] = "Your items are being restored" }
model.downloadErrorMessages = { en = "Check network alive to download the content", [""] = "Check network alive to download the content" }
model.descriptions = { en = "Kwik 5 bookstore sample", [""] = "Kwik 5 bookstore sample" }
model.titles = { en = "Library", [""] = "Library" }
--
model.gotoSceneEffect = "slideRight"
model.showOverlayEffect = "slideBottom"
--
M.new = function()
  return pageCommand.newBookstore(model)
end
--
M.model = model
--
return M
```

For the language-versioned variant of this store — two languages per book, `libraryEn`/`libraryJP`
and a version picker in the dialog — see [Book Versions]({{% relref "versions.md" %}}), which
documents the `kwik5-sample-bookstore-i18n` project.

`versions = {}` on both books means "one version, no language variants": the storefront then looks
up `<book>Icon` and `<book>_<lang>` in the page's scene group. `info` (the dialog's text) comes from
`titles/descriptions` above, which the model copies into `model.info` per language in `initPages()`.

A book can also carry `url`, `headers` and `auth` — its own origin and the credentials to read it,
so a paid book need not be world-readable. See
[A private bookshop]({{% relref "server.md" %}}#a-private-bookshop-per-book-origin-and-credentials);
neither field is set here, so this sample is fetched from `model.URL` exactly as before.


---
 Bookstore app contains the multiple kwik projects(books) inside. The lua files of each book are embedded in the app binary but the assets such as images, audio files of each book are not embedded in the app binary. They are downloadable from a web server. Due to Apple's regulation, Solar2D does not allow to load the lua files (programming code) via Internet. The lua files must be embedded in the app binary but the other assets can be transferred from http server to the app.

A library page controls which book to be loaded with In App Purchase. User clicks a book icon on thumbnail view on a library page, and a purchase dialog appears if user wants to buy one. A project called bookTOC(Table Of Content) contains library.psd and dialog.psd

When you like to add new books, you need to add the book to `Solar2D/App/bookstore.lua` (`model.books`) — the TOC book itself has no catalogue file.

>You can create as many as books but Bookstore is not designed to hold hundreds of books.

---
## Sample file

The sample is the `kwik5-sample-bookstore` project, rebuilt from the original bookstore draft
(`base-proj`). It is a Kwik 5 project created with `kwik new`, with the draft's books, PSDs and
`BookServer` copied in and adapted to the Kwik 5 page layout.

> **What was adapted from the draft**
>
> | draft (Kwik 4 era) | this project (Kwik 5) |
> | --- | --- |
> | `App/<book>/components/<page>/index.lua` (scene model) | `App/<book>/<page>.lua`; the CLI and editor look for the page at the book root, `components.<page>.index` stays as the runtime's fallback |
> | `App/bookTOC` had no `index.lua` | `App/bookTOC/index.lua` = `{ "library", "dialog" }` |
> | `LIBRARY_PAGES = {en = "scenes.library"}` | `{ en = "components.library", [""] = "components.library" }` — `""` is the single-language lookup, and `App.<TOC book>.components.<page>.index` is what `showOverlay()` builds |
> | `components/bookstore/index.lua` overwrites the shared model when required | `App/bookstore.lua` requires it **first**, then writes the project's values, so the project wins |
> | `config.lua` 320x480, suffixes 1.5/3.0 | 480x320 landscape, suffixes 2.0/4.0 — the pages compose into 1920x1280 PSD pixels, i.e. 480x320 design space at scale 0.25 |
>
> Every layer file's `layerProps` are PSD pixels with `x`/`y` as the layer **centre**; the runtime
> multiplies by 0.25. That is why the numbers in `components/<page>/layers/*.lua` and the layer
> bounding boxes in the PSD agree exactly.

```
  Photoshop
   ├── bookTOC
   │   ├── library.psd          the library page. layers: bg, rect3..rect12,
   │   │                        bookFreeIcon, bookOneIcon, bookOneLabel, restoreBtn,
   │   │                        purchaseBtn, savingTxt, savedBtn, downloadBtn
   │   └── dialog.psd           the purchase overlay. layers: bg, bookFreeIcon,
   │                            bookOneIcon, downloadBtn, hideOverlayBtn, infoTxt,
   │                            purchaseBtn, savedBtn, savingTxt (+ defaultIcon, unused)
   ├── bookFree
   │   ├── page1.psd  page2.psd  page4.psd  canvas.psd
   │   └── kwikconfig.json
   └── bookOne
       ├── page1.psd            bg, title, gotoBtn
       └── page2.psd            bg, gotoTOC, gotoTitle, gotoNextBook, gotoPreviousBook

  Solar2D
    ├── App
    │   ├── bookTOC
    │   │   ├── index.lua                  { "library", "dialog" }
    │   │   ├── library.lua  dialog.lua    page models (components.layers, page = { "bookstore" })
    │   │   ├── mediators/                 libraryMediator, dialogMediator, tableMediator
    │   │   ├── components/library/
    │   │   │   ├── layers/*.lua            one per PSD layer
    │   │   │   └── page/bookstore.lua      the page -> components.bookstore.index adapter
    │   │   ├── components/dialog/         same shape
    │   │   └── assets/images/{library,dialog}/<layer>.png|@2x|@4x
    │   ├── bookFree                       page1, page2, page4
    │   ├── bookOne                        page1, page2
    │   ├── bookstore.lua                  the model: books, TOC, library/dialog pages
    │   └── uiHandler.lua
    ├── config.lua                         480x320, scale adaptive, suffixes 2.0/4.0
    └── main.lua                           env.book = "bookTOC", env.page = "library"

  BookServer
    ├── bookshop/                          the packed assets.json + per-page zips (kwik bookserver pack)
    └── copyright.txt
```

`assets/images/<page>/<layer>.png` are the PSD layers cut at @1x/@2x/@4x (480x320, 960x640,
1920x1280 for a full-page layer); the bookstore's button layers are re-used per book by
`copyDisplayObject()`, which is why they are separate layers at their own rects.

BookServer
  - `kwik bookserver pack` walks `Solar2D/App/<book>/assets/` and zips each
    page folder into `BookServer/bookshop/<book>/`, writing `assets.json` (the zip's date and size)
    and `bg.png` (the online thumbnail) beside it, so the store can be exercised without the
    Simulator. The packer is the CLI's: `kwik bookserver pack bookFree bookOne`.

- Using node.js, install http-server and run

  ```
  cd BookServer
  http-server
  ```

  Set the url of http://localhost:8080/bookshop in Solar2D/App/bookstore.lua

  ``` lua
  -- App/bookstore.lua: load the plugin's example config first, then set the URL
  require("components.bookstore.index")
  local model = require("kwiksher.kwik").model
  --
  model.debug = false
  model.URL = "http://localhost:8080/bookshop/"
  ...
  ...
  ```

Solar2D

- Open main.lua with the simulator


---
## Solar2D

Solar2D project has main.lua in the root directory.

  ```
      ├─App
      │  ├─bookFree
      │  ├─bookOne
      │  ├─bookTOC
      │  ├─bookstore.lua
      │  └─uiHandler.lua
      ├─lua_modules
      │  └─kwiksher            the kwik 5 plugin: controller, components, commands

      build.settings
      config.lua
      main.lua
  ```

- main.lua

  The book and its first page are two fields in `env`; the bootstrap itself is done by
  `kwik.bootstrap(env.props)` further down the file.

  ```lua
  env.book = "bookTOC"
  env.page = "library"
  ```

  App/bookTOC/index.lua has a table of page names, so `env.page` names the page to open.

  ```lua
  local scenes = {
   "library",
   "dialog"
  }
  return scenes
  ```

- build.settings

  You may need to add permissions for your app. The following permissions are default
  ```
      android  = {
        usesPermissions  = {
            "android.permission.INTERNET",
            "android.permission.WRITE_EXTERNAL_STORAGE",
            "com.android.vending.BILLING",
            },
      },

  ```

- config.lua

  please add google license key for android device.

  ```
    license =
          {
              google =
              {
                  key = "Please set your google license key",
              },
          },
  ```

---
## bookTOC

**library.psd** shows the thumbnail of books and the buttons for purchase and download

<img src="{{< ref-img "./img/kwik5-library-psd.png" >}}" width="900" class="popup-image">

The composite above is `kwik5-sample-bookstore/Photoshop/bookTOC/library.psd` (1920x1280). Its layers
are the page: `bg`, `rect3`…`rect12` (the library grid and the button plates), `bookFreeIcon`,
`bookOneIcon`, `bookOneLabel`, `restoreBtn`, `purchaseBtn`, `savingTxt`, `savedBtn`, `downloadBtn`,
`statusTxt` (the status line), and the five filter layers `filterBar`, `filterOn`, `filterAll`,
`filterDownloaded`, `filterNotPurchased` — the last five come from their own file,
`Photoshop/bookTOC/libraryFilter.psd`, whose layer list is
`Photoshop/bookTOC/libraryFilter/page.layers.yaml`.

* Each `{{bookName}}Icon`

  it is a placeholder and the following layers are copied to the position of each `{{bookName}}Icon`

    * downloadBtn
    * savedBtn
    * savingTxt
    * purchaseBtn
* restoreBtn

  it restores a book purchased history from one of online store(Apple, Google, Amazon)

  > In Kwik 5 the placeholder is expanded at authoring time, so the PSD carries one icon layer per
  > book — `bookFreeIcon`, `bookOneIcon` — which is the name the runtime looks up
  > (`sceneGroup[book.name .. "Icon"]`). `copyDisplayObject()` places each copied button at
  > `icon + layer - content/2`, so a button's own position is the offset from the icon.

**dilaog.psd** shows a book image and the IAP buttons and information text

  <img src="{{< ref-img "./img/kwik5-dialog-psd.png" >}}" width="450" class="popup-image">

  In the Simulator, tapping `bookOneIcon` on the library page opens this page as an overlay
  (`MainMap.DisplayingDialog` → `DialogMap.INIT` → `DialogMap.BookNotPurchased`); the store's own
  screenshot helper captures the window at the editor preview scale, so the figure above is the
  PSD composite rather than a capture.

* downloadBtn
* savedBtn
* savingTxt
* purchaseBtn
* infoTxt
* hideOverlayBtn

  > `infoTxt` must be a text object — the dialog assigns `infoTxt.text`. The other layers are images.

---
## bookFree

The free book. `Photoshop/bookFree/` holds `page1.psd`, `page2.psd`, `page4.psd` and `canvas.psd`;
`App/bookFree/index.lua` lists the three pages, and `App/bookFree/page<N>.lua` is each page model.

- page1.psd — `bg`, `title`, `gotoBtn`

  <img src="{{< ref-img "./img/kwik5-bookfree-page1-psd.png" >}}" width="600" class="popup-image">

- page2.psd — `bg` and the goto buttons (`gotoTOC`, `gotoTitle`, `gotoPreviousBook`,
  `gotoNextBook`)

  <img src="{{< ref-img "./img/kwik5-bookfree-page2-psd.png" >}}" width="600" class="popup-image">

- Goto TOC
- Goto page1
- Goto Next Book

---
## bookOne

The paid book — the one the store unlocks. Its art is served from `BookServer/bookshop/bookOne/`,
so its `assets/images/page<N>/` entries are what the packer zips.

page1.psd — `bg`, `title`, `gotoBtn`

<img src="{{< ref-img "./img/kwik5-bookone-page1-psd.png" >}}" width="600" class="popup-image">

- page2.psd — `gotoTOC`, `gotoTitle`, `gotoNextBook`, `gotoPreviousBook`

  <img src="{{< ref-img "./img/kwik5-bookone-page2-psd.png" >}}" width="600" class="popup-image">

- Goto TOC
- Goto Title
- Goto Previous Book

---
## BookServer
Please use the script to zip the image, audio files as zip files

* `kwik bookserver pack` (was `compress_assets/main.lua`, a Solar2D app)

    ```lua

    command.setServerFolder("bookshop", "BookServer")

    local books = {
        {project = "bookFree", serverFolder = "bookFree"},
        {project = "bookOne", serverFolder = "bookOne"},
    }

    local onLineImages = {
        {project = "bookFree", serverFolder = "bookFree", image = "assets/images/page1/bg@4x.png"},
        {project = "bookOne", serverFolder = "bookOne", image = "assets/images/page1/bg@4x.png"},
    }
    ...
    ...
```

---
## TODO

Against what the samples now contain (`kwik5-sample-bookstore` for one language,
`kwik5-sample-bookstore-i18n` for the versioned store). Done items say where the work landed.

- [x] **library.psd, dialog.psd** — both are in the sample (`Photoshop/bookTOC/`) and drive the
  library and dialog pages.
- [x] **textLabels.psd, page_custscene.psd** — neither existed in any draft (the drafts kept the
  labels as ordinary layers inside library/dialog, and the cut-scene page as code only), so both are
  now scaffolded in the sample from a YAML layer list, built with the CLI, and used:

  ```bash
  kwik script run create_layered_psd Photoshop/bookTOC/textLabels/page.layers.yaml \
                                  Photoshop/bookTOC/textLabels.psd
  ```

  * `Photoshop/bookTOC/textLabels.psd` — the words as plates: `labelRestore`,
    `labelDownloadAll`, `labelBack`, `labelBuy`, `labelDownload`, `labelSaved`, `labelLibrary`,
    `labelTable`, `nameBookFree`, `nameBookOne`, `loadingTxt`. Its layers are cut into
    `App/bookTOC/assets/images/textLabels/`, but only **two** of them are read at runtime:
    `nameBookFree` and `nameBookOne`, the cut scene's name plate (and the same two plates, copied
    into `assets/images/table/`, are the table's Name column). The `label*` plates are not drawn
    anywhere — each page rasterises its own words (`library.psd`'s `restoreBtn`, `table/restore.png`,
    `table/downloadAll.png`, `table/back.png`, `page_custscene/loadingTxt.png`) — so they are library
    art, not wiring:

    <img src="{{< ref-img "./img/kwik5-textlabels-plates.png" >}}" width="620" class="popup-image">

  * `Photoshop/bookTOC/page_custscene.psd` — `scrim` (dark full-page plate), `spinner`, `loadingTxt`.
    That is the new `cutscene` page (`App/bookTOC/cutscene.lua` + its component): it shows the scrim,
    the spinner and "Loading…", puts up the pending book's name from `textLabels.psd`, holds 900 ms,
    then opens the book. `App/bookstoreNav.lua` is the entry point —
    `nav.open("bookOne")` — and it dispatches the store's own switch event with
    `appName = bookName, gotoPage = "page1"` (without `gotoPage` the store asks the *current* app for
    a view named after the book and fails). Verified: table → name tap → `cutscene` → `page1.lua
    onInit` of `bookOne`.

    <img src="{{< ref-img "./img/kwik5-cutscene-elements.png" >}}" width="900" class="popup-image">

    Two things to know about that page as it stands. The `scrim` layer is drawn as a **solid-colour
    rect**, not as its PNG, and the `spinner` is a flat plate (colour `#2a3038`) that nothing rotates
    — the mock has no spinner art, so the page holds a square up. And `nameBookFree` /
    `nameBookOne` are dark on white, so on the near-black scrim they are drawn on a light chip; without
    it the book's name is invisible, which is how this page first shipped.

- [x] **restore.psd / showOverlay** — `restore` is a layer of `library.psd` (`restoreBtn`), not its own
  file, and the overlay path is in use: `restoreBtn` → `IAP.restorePurchases()`, and `app:showOverlay`
  → `components.dialog.index` for the purchase dialog:

  <img src="{{< ref-img "./img/kwik5-dialog-elements.png" >}}" width="900" class="popup-image">

- [x] **library filter**

  - [x] `All / Downloaded / NotPurchased` — done in the single-language sample; the state machine
    still builds an empty `filter` table (`smc/bookstoreFSM.lua`) and `view/thumbnail.lua`'s
    `create(filter)` still never reads it, so the filter is applied on top of the store instead of
    through it (see the bullet list above for what that means). What landed:
    `Photoshop/bookTOC/libraryFilter/page.layers.yaml` + `libraryFilter.psd` (built with
    `kwik script run create_layered_psd`), `Scripts/library_filter_layers.py` (cuts the PSD into
    `App/bookTOC/assets/images/library/filter*.png` at @1x/@2x/@4x and writes the five layer files),
    the five layers added to `App/bookTOC/library.lua`, and `App/bookstoreFilter.lua`. The i18n twin
    does not have it yet.

- [x] **build.settings — omit the editor template** — done: `excludeFiles.all` lists
  `lua_modules/kwiksher/resources/template/*` (plus the icons and the `.command`/`.bat`/`.vbs`
  helpers), which is what `editor.template/assets` became in Kwik 5.

- [ ] **library page portrait** — not implemented, and left out of scope on purpose: the pages are
  1920×1280 landscape only, and the sample's editor window is 960×640 to match.

- [x] **restore**

  - [x] **download all** — `status.downloadAll()` in `Solar2D/App/bookstoreStatus.lua`: a long tap on
    `restoreBtn`, or the `Download all` cell of the table page, walks the books through the store's
    own transitions (`smc:clickImage` → `smc:startDownload` → `smc:backThumbnail`), one at a time.
    A download started that way leaves `Application Support/<book>_assets.json` with `date` but no
    `size`, and `downloadManager.isUpdateAvailable` compares both against the server's
    `assets.json`, so a book that was just fetched reads as `update` for ever — and `pending()` only
    lists books that are *not* downloaded, so "Download all" never revisits it.
    `status.reconcile(book)` fills the sizes in from the copy the download manager fetched into the
    sandbox's `tmp/`, and `statusOf` calls it once per book when it first sees that `update`; with
    it the run ends on `bookFree: saved`, without it on `bookFree: update`.
  - [x] **status recovered (downloaded) book** — `status.booleans(book)` /
    `downloadManager.hasDownloaded` feed both the status line on the library and the table view.

- [x] **scroll view for library/table page** — done: `App/bookstoreScroll.lua`, attached in
  `components/table/page/statusTable.lua` (rows `ROW_FIRST + 30·n`, window 90…300 design px, clipped
  by visibility) and in `components/library/page/bookstore.lua` (the grid block; with the twelve
  cells the page declares it fits exactly, so the library's offset clamps at 0 and only the table
  scrolls once there are more than about seven books). `scroll` is one of the plugin's layer
  classes, but its content comes from the PSD group it was exported with, and the table's rows are
  built at runtime, which is why this is code and not a page-model change.


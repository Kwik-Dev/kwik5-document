---
title: "Components"
weight: 1
aliases:
  - "/advanced/bookstore/components/"
translation: pending
translation_note: English body; Japanese pending
---

bookstore consists of the following files and modules




## Photoshop files

Both figures below are the composites of the PSDs in `kwik5-sample-bookstore/Photoshop/bookTOC/`,
1920x1280. (There is no `table.psd`: the draft's `components/table` page was an unfinished
materialui experiment with no scene and no art, and is not part of the sample.)

### library.psd

{{<img src="./img/kwik5-library-psd.png" width="600" class="popup-image">}}

### dialog.psd

  {{<img src="./img/kwik5-dialog-psd.png" width="400" class="popup-image">}}

### table.psd — designed, not in the project

The library as a **table**: one row per book, the four states as columns, with `Restore` and
`Download All` in the corner. It is the design behind the status columns and the bulk download, and
it is the one PSD of the set that does not exist as a file:

{{<img src="./img/kwik5-bookstore-table.png" width="800" class="popup-image">}}

* the capture is the draft's mock, kept from this page's previous revision — there is no
  `Photoshop/bookTOC/table.psd` in `base-proj` (only `library.psd` and `dialog.psd`) and none in
  `kwik5-sample-bookstore`, so no composite can be rendered from a PSD the way the two above are
* the draft's page for it (`App/bookTOC/components/table/`, fed by `mediators/tableMediator.lua`)
  was never listed in `index.lua` and built on materialui (`Solar2D/extlib/materialui`,
  `components/mui`) — neither is in a Kwik 5 project, so the page was not carried over. The
  mediator is still in the sample's `mediators/`, which is why the tree above lists it
* the page now exists in the sample — `App/bookTOC/table.lua`,
  `components/table/page/statusTable.lua` — with the cells drawn as pre-rendered **images**
  (`App/bookTOC/assets/images/table/<key>.png|@2x|@4x`), not as text objects: a `dynamictext` cell
  is created with the right string and position yet does not draw in the editor preview, which is
  the issue recorded as `i18n-2` in the i18n sample. The values come from
  `status.booleans(book)`; a book whose store inventory is not up shows `?`

---
## Solar2D components

- App/bookTOC

  ```
  ├── App
  │   ├── bookFree
  │   ├── bookOne
  │   ├── bookTOC
  |        ├── index.lua             ⭐️ { "library", "dialog" } — the scene list
  |        ├── library.lua           ⭐️ page model (components.layers, page = { "bookstore" })
  |        ├── dialog.lua            ⭐️ page model
  |        ├── table.lua             ⭐️ the table view (page = { "statusTable" })
  |        ├── cutscene.lua          ⭐️ the open-a-book screen (page = { "cutscene" })
  |        ├── mediators
  |        |      ├── libraryMediator.lua
  |        |      ├── dialogMediator.lua
  |        |      └── tableMediator.lua
  |        ├── assets
  |        |      ├── images/library/<layer>.png|@2x|@4x
  |        |      └── images/dialog/<layer>.png|@2x|@4x
  |        ├── components
  |        |      ├── library
  |        |      |      ├── layers
  |        |      |      |      ├── bg.lua
  |        |      |      |      ├── rect3.lua … rect12.lua
  |        |      |      |      ├── bookFreeIcon.lua
  |        |      |      |      ├── bookOneIcon.lua
  |        |      |      |      ├── bookOneLabel.lua
  |        |      |      |      ├── downloadBtn.lua
  |        |      |      |      ├── purchaseBtn.lua
  |        |      |      |      ├── restoreBtn.lua
  |        |      |      |      ├── savedBtn.lua
  |        |      |      |      └── savingTxt.lua
  |        |      |      └── page
  |        |      |            └── bookstore.lua ⭐️
  |        |      └── dialog
  |        |             ├── layers
  |        |             |      ├── bg.lua
  |        |             |      ├── bookFreeIcon.lua
  |        |             |      ├── bookOneIcon.lua
  |        |             |      ├── downloadBtn.lua
  |        |             |      ├── hideOverlayBtn.lua
  |        |             |      ├── infoTxt.lua
  |        |             |      ├── purchaseBtn.lua
  |        |             |      ├── savedBtn.lua
  |        |             |      └── savingTxt.lua
  |        |             └── page
  |        |                   └── bookstore.lua ⭐️
  │        └── (main.lua from the draft is replaced by Solar2D/main.lua)
  │
  ├── App/bookstore.lua               ⭐️ the store's model: books, TOC, library/dialog pages
  ├── App/bookstoreStatus.lua          ⭐️ statusOf / statusLine / booleans / pending / downloadAll / reconcile
  ├── App/bookstoreNav.lua             ⭐️ nav.open(book) — cut scene, then the switch event
  ├── App/bookstoreFilter.lua          ⭐️ the library's All / Downloaded / Not purchased filter
  ├── App/bookstoreScroll.lua          ⭐️ the scroll view the library and table pages use
  └── App/uiHandler.lua
  ```

  Both `page/bookstore.lua` and the Kwik 5-era spelling `pages/bookstore.lua` work: the
  class name in the page model picks the folder (`page = { "bookstore" }` →
  `components/<page>/page/bookstore.lua`, `pages = { "bookstore" }` →
  `components/<page>/pages/bookstore.lua`). The sample carries the draft's `page/`.

  `App/bookstore.lua` is where the model lives now; the plugin's own
  `lua_modules/kwiksher/kwik/components/bookstore/` carries the controller, view, smc and the base
  model, and `App/bookstore.lua` fills it in. Requiring `components.bookstore.index` writes that
  file's example config onto the shared model, so load it **first** and set your values after it.

---
### Where the code lives

Four paths, two owners. Confusing them is the usual reason a bookstore project "does nothing":

| path | owner | what it is |
| --- | --- | --- |
| `Solar2D/lua_modules/kwiksher/kwik/components/bookstore/` | **plugin** — installed by `kwik new` / `kwik install`, replaced wholesale by `kwik update`, shipped as Lua 5.1 bytecode | the engine: `index.lua` (its example config plus `new()`), `controller/` (`pageCommand`, `command`, `IAP`, `downloadManager`), `model/base.lua` (the defaults: `backgroundImg = "bg.png"`, `bookShelfType`, the alert messages), `smc/` (the state machine) and `view/` (library thumbnails, dialog). It is what `require("components.bookstore.index")` reaches, because the plugin puts its own `components/` tree on `package.path`. |
| `Solar2D/App/bookstore.lua` | **project** | the data, not the code: `model.books`, `TOC`, `LIBRARY_PAGES`, `DIALOG_PAGES`, `URL`. It requires the plugin's `index` **first** — that file writes its own example config onto the shared model — and then sets the project's values, so it is the last writer. |
| `Solar2D/App/<TOC book>/components/<page>/page/bookstore.lua` | **project** | the page adapter. `page = { "bookstore" }` in the page model makes the runtime require this file; it forwards `init` / `create` / `didShow` / `destroy` to `components.bookstore.index`. |
| `Solar2D/components/store/` | **project** — ships with the template, unrelated to the store | **not** the bookstore. It is the *simple unlock* IAP glue: `model.lua` (product catalogue), `IAP.lua` (the `iap_badger` wrapper, with the `salt`/`debug` you edit for a device build) and `view.lua` (alert + blocking spinner). Page locks (the guard at the top of the plugin's `controller/scene.lua`, whose `components/kwik/page_unlock.lua` module is part of the plugin source tree) and the Buy Product / Restore commands reach it as `components.store.IAP`. A bookstore has its own purchase path in the plugin's `controller/IAP.lua`, so this folder sits unused — leave it, it costs nothing and a page-lock project needs it. |

There is **no** `Solar2D/components/bookstore/` in this project. The draft had one, in the kwik4
layout where the project carried its own copy; in Kwik 5 the engine belongs to the plugin and the
project keeps only the model and the adapter above.

bookstore component is defined in the page's components table. This calls bookstore.lua

- App/bookTOC/library.lua

  ```lua
    local sceneName = ...
    --
    local scene = require('controller.scene').new(sceneName, {
        name = "library",
        components = {
          layers = {
              {  bg ={ } },
              {  filterBar ={ } },
              {  filterOn ={ } },
              {  filterAll ={ } },
              {  filterDownloaded ={ } },
              {  filterNotPurchased ={ } },
              {  rect3 ={ } }, … {  rect12 ={ } },
              {  bookFreeIcon ={ } },
              {  bookOneIcon ={ } },
              {  bookOneLabel ={ } },
              {  restoreBtn ={ } },
              {  purchaseBtn ={ } },
              {  savingTxt ={ } },
              {  savedBtn ={ } },
              {  downloadBtn ={ } },
              ...
          },
          audios = {  },
          groups = {  },
          timers = {  },
          variables = {  },
          page = { "bookstore" }
        },
        commands = {  },
        onInit = function(scene) print("onInit") end
    })
    --
    return scene
  ```

- App/bookTOC/components/library/page/**bookstore.lua**


  ```lua
  local _M = {}

  local bookstore = require("components.bookstore.index").new()
  --
  function _M:init(UI)
  end
  --
  function _M:create(UI)
    -- the layer objects are indexed on UI.sceneGroup, not on UI.scene.view
    bookstore:init(UI.sceneGroup, UI.props)
  end
  --
  function _M:didShow(UI)
    bookstore:setSceneGroup(UI.sceneGroup)
  end
  --
  --
  function _M:destroy(UI)
    bookstore:destroy()
  end
  --
  return _M
  ```
  The adapter calls **components.bookstore.index** (the plugin's engine); the model values it reads come from **App/bookstore.lua**.
---
### model

- [x] in `App/bookstore.lua` (it used to be `components/bookstore/model.lua`)

The plugin's `lua_modules/kwiksher/kwik/components/bookstore/model/base.lua` is the base the store
reads; `App/bookstore.lua` fills it in. The whole file is on the [Bookstore](../) page under
*App/bookstore.lua* — the two lines that matter here are the page names, because they are what turns
a page into the store:

```lua
require("components.bookstore.index") -- the plugin's example config, loaded first
local model = require("kwiksher.kwik").model
--
model.TOC = "bookTOC"
model.LIBRARY_PAGES = { en = "components.library", [""] = "components.library" }
model.DIALOG_PAGES = { en = "components.dialog", [""] = "components.dialog" }
```

`components.library` / `components.dialog` are module paths, not file paths: the store asks the TOC
app for `components.<page>.index`, which is `App/bookTOC/components/<page>/index.lua` — or, in this
project, the `<page>.lua` page model at the book root. The `""` key is the single-language lookup,
because `env.lang` is empty here.

  - debug

    if true, IAPBadger is in debug mode.

  - URL

    if book assets are downloadable, please set the server url

  - LIBRARY_PAGES

    bookstore shows one of library page with lang value

  - DIALOG_PAGES

    bookstore shows one of dialog with lang value

  - name

    the name for IAP catalog. You may create another model.lua with a different name

  - books

    - name

    - versions

      you can put language codes for multilingual books.

      > you may invent a new lang code for versions.
      For example, instead of language code, use blue, red, green of colors as version

    - titles

    - descriptions

    - isFree

      true or false

    - isOnlineImg

      if **true**, the thumbnail is fetched from the server:
      `URL .. name .. version .. "/" .. (backgroundImg or image)` — see
      `view/thumbnailUtil.lua` (`if book.isOnlineImg then CMD:setButtonImage(...)`) and
      `downloadManager.setButtonImage`. This sample sets it true for both books.

      if **false**, the thumbnail stays the embedded layer image already in the App folder, and
      `image` is only the path recorded for it.

    - image

      thumbnail image path

    - productNames

      if debug is false, productNames should be replaced with values of Apple store, Google play, Amazon store

---
### view

The store's look is the page's own: the library's thumbnails and buttons are the PSD layers, and
`components/bookstore/view/*` only copies, positions and toggles them.

The library also shows a status **line**, from a page layer rather than from plugin code: the page
carries `statusTxt` (`dynamictext`), and `App/bookstoreStatus.lua` fills it —
`statusLine()` → `"bookFree: saved   bookOne: buy"`. A layer renders because the page's own layer
machinery draws it; a `display.newText()` created from the page adapter did not appear in the editor
preview, which is why the line lives in the page.

`components/bookstore/view/thumbnailUtil.lua` — `refreshButton()` is what a reader sees as "status":
the saved, purchase and download plates are shown or hidden per book (`savedBtn` alpha 1 when the
book is on the device, `purchaseBtn` alpha 0 when it is not for sale). The sample does not add a
status label of its own; it ships `Solar2D/App/bookstoreStatus.lua` for a project that wants one:

```lua
local status = require("App.bookstoreStatus")
status.init(model, lang)                 -- once, from the library page adapter
print(status.statusLine())               -- "bookFree: saved   bookOne: buy"
print(#status.pending())                 -- books paid for but not downloaded yet
status.downloadAll(function() … end)     -- long tap on restoreBtn: fetch them one at a time
```

`downloadAll()` walks the books through the store's own transitions (`smc:clickImage(book)` →
`smc:startDownload(book, version)` → `smc:backThumbnail()`), because a bare
`downloadManager.startDownload()` leaves the machine in `ThumbnailDisplayed`, where its `onSuccess`
handler raises `Undefined Transition`.

`components/bookstore/view/marker.lua` — the red "update available" dot drawn at a thumbnail's
corner while `isUpdateAvailable(book)`. It is the only badge the plugin draws; there is no online /
downloaded icon, and this sample's PSDs contain no marker layer (it is drawn at runtime).

`components/bookstore/view/spinner.lua` — `obj:updateText()`, the progress line inside the purchase
dialog while an asset zip downloads. The draft's two 2020 captures of the marker and that text were
removed from this page: they showed a kwik4 app whose layers (a red dot, a `left min:sec` label)
this sample does not have.

- components/bookstore/view/marker.lua

  ```lua
  local M = {}
  --
  function M.new (dst, group)
      print(dst, group)
      if dst.updateMark == nil then
          local obj = display.newCircle(0,0,4)
          obj.x = dst.x + dst.width/2
          obj.y = dst.y - dst.height/2
          obj:setFillColor(1,0,0)
          group:insert(obj)
          dst.updateMark = obj
      else
          dst.updateMark.alpha = 1
      end
  end
  ---
  return M
  ```
- components/bookstore/view/spinner.lua

```lua
local M = {}
--
function M.new (host)
    local obj = {}
    local spinner
    obj.host = host
    --
    function obj:show(host)
        if not spinner then
            spinner = display.newGroup()
            local hostName = host or obj.host or ""
            --Place a progress spinner on screen and tell the user the app is contating the store
            local spinnerBackground = display.newRect(0,0,360,600)
            spinnerBackground:setFillColor(1,1,1,0.75)
            --Spinner consumes all taps so the user cannot tap the purchase button twice
            spinnerBackground:addEventListener("tap", function() return true end)
            local spinnerText = display.newText("Contacting " .. hostName .. "...", 0, -20, native.systemFont, 18)
            spinnerText:setFillColor(0,0,0)
            --Add a little spinning rectangle
            local spinnerRect = display.newRect(0, 0,35,35)
            spinnerRect:setFillColor(0, 0)
            spinnerRect:setStrokeColor(1,1,1)
            spinnerRect.strokeWidth = 2
            transition.to(spinnerRect, { time=4000, rotation=360, iterations=999999, transition=easing.inOutQuad})
            --Create a group and add all these objects to it
            spinner:insert(spinnerBackground)
            spinner:insert(spinnerText)
            spinner:insert(spinnerRect)
            spinner.x, spinner.y = _W/2, _H/2
            spinner.spinnerText = spinnerText
        end
    end
```

* updateText
    * startTime: the start time of a book download
    * size: the size in progress
    * bookSize:the total size of assets of a book

    ```lua
    function obj:updateText()
        local percent = self.size/self.bookSize
        local sec     = os.difftime( os.time(), self.startTime)
        local remain  = math.floor(sec * (1.0/percent))
        local time    = os.date("*t", remain)
        self.spinnerText.text = math.floor(percent*100).." % (" ..self.size .."/" ..self.bookSize .." Mb) \n left " ..time.min..":"..time.sec
    end
    ```



---

### controller

These functions are available for page&book navigation. You can set it for an event action.

- components/bookstore/controller/pageCommand.lua
  - gotoTOC()
  - showView(page, options)
  - gotoSceneBook(book, page, version)
  - gotoSceneNextBook(version)
  - gotoScenePreviousBook(version)
  - gotoScene(event, version)
    - event = {target = {selectedPurchase= "bookOne"}}


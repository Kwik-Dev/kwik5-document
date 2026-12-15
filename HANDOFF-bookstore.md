# HANDOFF — the bookstore sample, the i18n sample, and the bookstore pages in the manual

Status: **both samples render.** The single-language sample is finished and verified — the library
filter (All / Downloaded / Not purchased), the scroll view, the cut scene and annotated screenshots
of the whole GUI all landed, in two commits with an open PR. **`i18n-1` is solved** (§3): the versioned
sample's blank library page was the editor `scale`, and its page now renders as `libraryEn.psd`
designs it; what it still lacks is the single-language sample's glue (status line, table, cut scene,
filter, scroll) — that is the open work. The manual is updated, green and pushed with a second open
PR. This file is outside `content/`, so Hugo does not publish it.

---

## 1. What exists, and where

| tree | state | what it is |
| --- | --- | --- |
| `~/GitHub/kwik5-sample-bookstore` | **2 commits, pushed, PR open** — `af361a2` (the sample) then `277512b` (the labelled figures + the three fixes it exposed) on branch `gui-labels`; **`main` is protected**, so direct pushes to it are refused — PR https://github.com/Kwik-Dev/kwik5-sample-bookstore/pull/1 | the bookstore sample: `bookTOC`(library, dialog, table, cutscene), `bookFree`(page1, page2, page4), `bookOne`(page1, page2); PSDs, `BookServer/`, project glue, `docs/BOOKSTORE.md`, `docs/img/` |
| `~/GitHub/kwik5-sample-bookstore-i18n` | 1 commit, still uncommitted; **this is the open work** | the versioned sample: `bookTOC`(libraryEn, libraryJP, dialogEn, dialogJP) + `book01en`, `book01jp`, `book02en`, `book02jp`; `ISSUES.md` holds `i18n-1` and `i18n-2` |
| `~/GitHub/kwik5-document` | **2 branches, pushed, PR open** — `docs/bookstore-followups` (`3e9c045`, the section + filter/scroll/reconcile) and `docs/bookstore-figures` (`35954c6`, stacked on it, the labelled figures); PR https://github.com/Kwik-Dev/kwik5-document/pull/31 targets `develop` from the figures branch, so it carries **both** commits | `content/advanced/bookstore/` (6 pages + 18 figures) and this file |

Source of the content: `~/workspace/kwik/base-proj` (the old draft). Copied and adapted, never
touched.

---

## 2. The single-language sample — done, verified

```bash
cd ~/GitHub/kwik5-sample-bookstore
kwik book list            # bookTOC(library, dialog, table, cutscene), bookFree(p1,p2,p4), bookOne(p1,p2)
kwik asset check bookTOC # ok, "model.lua is consistent with the code and the files"  (same for bookFree/bookOne)
kwik run                 # MainMap.ThumbnailDisplayed, 0 Lua errors
```

Project glue written for it (this is the part that is not the plugin's):

- `Solar2D/App/bookstore.lua` — the model. It **requires `components.bookstore.index` first**
  (that plugin file writes its own URL/TOC/books onto the shared model), then sets the project's
  values; `LIBRARY_PAGES`/`DIALOG_PAGES` are `components.library`/`components.dialog` plus a `""` key
  (the single-language lookup, because `env.lang` is `""`).
- `Solar2D/App/bookstoreStatus.lua` — `statusOf(book, version)` → `saved|update|get|buy`,
  `statusLine()` → `"bookFree: saved   bookOne: buy"`, `booleans(book)` → the four states +
  `update`, `pending()`, `downloadAll(onDone)`.
  `purchased` is `nil` when iap_badger has no inventory yet (off the store page) and the table prints
  `?` for it.
- `Solar2D/App/bookstoreNav.lua` — `nav.open("bookOne")` shows the cut scene and then dispatches
  `changeThisMug` with `appName` **and `gotoPage`**; without `gotoPage` the store asks the *current*
  app for a view named after the book and errors.
- `Solar2D/App/bookTOC/components/{library,dialog}/page/bookstore.lua` — the page adapters
  (`page = { "bookstore" }`), each defining `destroy` (the lifecycle name; `toDispose` kept as an
  alias).
- `Solar2D/App/bookTOC/components/table/page/statusTable.lua` — the table view
  (`page = { "statusTable" }`), opened by tapping the library's status line.
- `Solar2D/App/bookTOC/components/cutscene/page/cutscene.lua` — the open-a-book screen
  (`page = { "cutscene" }`), reached from a table row's name.
- `Solar2D/App/bookstoreFilter.lua` — **the library filter**: All / Downloaded / Not purchased. The store carries a `filter` argument through `showThumbnail` → `createThumbnail` →
  `view.thumbnail:create(filter)` but that view never reads it, so the filter is applied to the page's
  own `<book>Icon` / `<book>Label` layers through `status.statusOf` (`update` counts as downloaded;
  `buy` is the only "not purchased" state). The bar is `Photoshop/bookTOC/libraryFilter.psd`, authored
  from `libraryFilter/page.layers.yaml`; `Scripts/library_filter_layers.py` cuts it and writes the five
  layer files.
- `Solar2D/App/bookstoreScroll.lua` — scrolls a *list of existing objects* (nothing is reparented, no
  names change, so the store still finds its layers and taps stay where they were put). The finger
  drags the page's `bg` layer; offsets clamp at both ends; rows outside the window are hidden by
  visibility because the preview has no stencil. The table's rows come from the model
  (`ROW_FIRST + 30·n`, window 90…300); the library's grid fits exactly, so it never moves.
- `BookServer/pack_assets.py` — writes `bookshop/<book>/{assets.json,images/*.zip,audios/*.zip,bg.png}`
  without the Solar2D `compress_assets` app. **Archives must be rooted at `<page>/`** or the runtime
  cannot move them into `Application Support/<book>/<asset>/`.

Verified end to end (BookServer served on :8080): `downloadAll` → `downloadable_bookFree.json 6` →
`startDownload #downlodables 6` → `moveAsset` → `bookFree/copyright.txt` → status flips to `saved`;
table → name tap → `cutscene` → `page1.lua onInit` of `bookOne`.

**`status.reconcile(book)`** exists because that first step did *not* end on `saved` unaided: a
download started through the state machine leaves `Application Support/<book>_assets.json` with
`date` but no `size`, `downloadManager.isUpdateAvailable` compares both, so the book read as `update`
for ever and `pending()` (which only lists books that are *not* downloaded) never revisited it.
`reconcile` fills the missing sizes from the copy the download manager fetched into the sandbox's
`tmp/`, and `statusOf` calls it once per book. It must **not** copy `date` — that erased a real "a
newer version is on the server" signal, which is what the red update marker is for.

---

## 3. `i18n-1` — solved: it was the editor scale, not the page

`~/GitHub/kwik5-sample-bookstore-i18n/ISSUES.md` has the full write-up. Short form: the page was not
broken, `Solar2D/main.lua` set **`scale = 1`** in its development `env.props` where the
single-language sample sets **`scale = 2`**. Pages compose into 1920x1280 PSD pixels (480x320
content), so at `scale = 1` the page is drawn at half size in the middle of the editor window — and
in the 590x960 portrait window the earlier session used, at half size *and* clipped, which is the
"white sheet with one cyan block". It is `scale = 2` now and the page renders as designed
(`content/advanced/bookstore/versions.md` carries the screenshot).

**The geometry was never at fault.** A probe printing the object each layer file creates for the same
457x227 plate at PSD (431.5, 226.5) gave, in both projects:

```
bg 480x320 @ (480,320)      cover 114.25x56.75 @ (347.875,216.625)
```

i.e. PSD / 4 plus the half-window offset. After `M:setProps(layerProps)` the module table's
`M.width` / `M.x` are **nil** in both — the normalised values live on the instance, so print
`obj.*` in `create()`, never `self.*`/`M.*` at module scope. This also rules out the earlier
suspicions about `kind = "pixel"` vs `kind = pixel`, and about the two exporter versions.

Still different from the PSD, both cosmetic: the pale `New` banners, and the store positioning the
Saving…/Saved/Purchase/Download plates itself instead of leaving them inside `dummy`.

`i18n-2` (same file) still stands: **`dynamictext` layer text does not draw in the editor preview** —
the class creates a `display.newText` with the right string/position/alpha and nothing appears. Build
UI from images, not text layers, until that is fixed (that is why the table and the cut scene are
image plates).

---

## 4. The manual

```bash
cd ~/GitHub/kwik5-document
python3 scripts/check-docs.py     # exit 0 — 356 files, 65 baselined
hugo --quiet --destination /tmp/x # exit 0; 15 image references on the bookstore pages, 0 broken
```

`content/advanced/bookstore/` = `_index.md` (the store, the model, the status/table, the TODO),
`steps.md`, `components.md` (file trees including *Where the code lives*), `server.md`,
`simulator.md`, `versions.md` (the i18n sample + its known issue). Figures are composites of the real
PSDs (`kwik5-*-psd.png`), plus `kwik5-library-status.png` (screenshot crop) and the recovered
`kwik5-bookstore-table.png` (the `table.psd` mock — the design, not a PSD that exists).

TODO still open in `_index.md`: **library page portrait only** — the operator left it out of scope
on purpose. The library filter and the scroll view are done (§2); UXP and *Test versions* were
dropped at the operator's request earlier.

Every figure now carries numbered callouts with a legend beside it
(`kwik5-{library,table,cutscene,dialog}-elements.png`, `kwik5-filter-states.png`,
`kwik5-textlabels-plates.png`), and they are crops of the *running* app, not of the PSDs. Two claims
they disproved are now corrected in the text: `textLabels.psd` is read for `nameBookFree` /
`nameBookOne` only (the nine `label*` plates are library art — each page rasterises its own words),
and the cut scene's spinner is a flat plate nothing rotates.

---

## 5. Environment facts that cost time — read before debugging

- **Skins.** The two installed Kwik skins are **mislabelled**: `kwikEditorLandscape` declares
  590×960 and opens as the **960×590 landscape** window (Solar2D applies `build.settings`'
  `landscapeRight` as a 90° rotation), while `kwikEditorLandscape960x590` declares 960×590 and opens as
  a **590×960 portrait** window that crops the page. Use `kwikEditorLandscape`. The simulator
  **ignores `-skin`** once it has a preference; the remembered skin lives in
  `defaults read com.coronalabs.Corona_Simulator skin`.
- **The window is 960×590 and a page is 480×320 (3:2)**, so `scale = "adaptive"` fills it and crops
  25 px off the top and the bottom — the library's status line and its `Restore` plate sit on the
  clipped edge. The sample ships a **960×640 skin** instead (exactly the page at scale 2):
  `kwik script run --script Scripts/editor_skin.py editor_skin`. Do not reach for
  `scale = "letterbox"` — it magnifies instead of fitting.
- **`kwik screenshot`** writes `.kwik/logs/screenshot.png`, and its size does not track the content
  1:1 (480×295 for a 960×590 content, 295×480 for 590×960). Do not derive layout from its pixels;
  print object coordinates (`obj:localToContent(0,0)`) instead.
- **Scene group transform.** `UI.sceneGroup` carries `xScale` and an offset
  (`x = contentWidth*(1-scale)`), so a layer's own coordinates are not screen coordinates; page
  objects must be placed relative to the page's `bg` layer.
- **Text.** `display.newText` created from a page component does not render; `display.newText` in a
  *layer*'s own file (or assigning `.text` on a layer object after the page is on stage) can. Images
  always render. Use images (`i18n-2`).
- **`dynamictext` layers** read their string from a page variable named in
  `properties.variable` (`layer_dynamictext:create` → `UI:getVariable`), supplied in the component's
  `init` (which runs before the layers are created). Setting `.text` on the layer object does
  nothing for them — but it *does* work for an ordinary text layer, which is how the library's
  `statusTxt` gets its line.
- **Text is rasterised small unless the layer list says otherwise.** `create_layered_psd` shrinks a
  font until the wrapped block fits the box **minus** its default padding (30 / 14 px, line height
  1.25), so a 56 px plate fits only a ~13 px font. Both `textLabels` and `page_custscene` now pass
  `padding_x` / `padding_y: 0` and `line_height: 1.0`; the filter bar was authored that way from the
  start. `Scripts/cut_plates.py` cuts a PSD build into `assets/images/<page>/` at @1x/@2x/@4x.
- **Dark plates on a dark scrim disappear.** `textLabels`' name plates are `#101010` on white; on the
  cut scene's `#101418` scrim the book's name was invisible until the page put a light chip behind
  it (`chip:setFillColor(0.96, 0.94, 0.90, 0.95)`).
- **The store's state machine.** Reaching it: `require("components.bookstore.smc.bookstoreFSM").getInstance()`;
  the *state* lives on `fsm.smc` (`fsm.smc:getState().name`), not on the instance. Undefined
  transitions raise (`StoreManagerState:Default`), so a download must go
  `smc:clickImage(book)` → `smc:startDownload(book, version)` → `smc:backThumbnail()`.
  `NetworkMap.Downloading:Entry` calls `ctxt:startDownload()` **without a book**, so every download
  logs `Error smc:startDownload id is null` + a traceback — harmless (the download already started),
  but a plugin bug worth reporting.
- **Stale download state** makes a correct download look broken: clear
  `~/Library/Application Support/Corona Simulator/<SANDBOX>/{Application Support/<book>_assets.json,
  Application Support/<book>, tmp/downloadable_<book>.json}` before testing `downloadAll`, or the
  book looks "already current" and `startDownload` reports `0` downloadables.
- **`kwik interact send`** only targets *layer* objects (`UI.layers`), not runtime-created ones, so it
  cannot drive the table's cells; use a temporary `timer.performWithDelay` probe instead.

---

## 6. Where the work stands, and what is next

1. **Mirror the glue into `kwik5-sample-bookstore-i18n`** — `bookstoreStatus` / `bookstoreNav` /
   `bookstoreFilter` / `bookstoreScroll` / the `cutscene` page — keeping the per-language lookup
   (`LIBRARY_PAGES = { en = …, jp = … }` instead of the `""` key). Its library PSD has no
   `statusTxt` layer and no filter bar yet, and its `New` banners come from the PSD rather than from
   `view/marker.lua`, so the filter needs a `libraryFilter`-style bar authored for `libraryEn`/
   `libraryJP` the way `Photoshop/bookTOC/libraryFilter` was for the single-language page.
2. Then re-verify a version pick + download for `book01en` (its `BookServer/bookshop/` is already
   packed) and `kwik asset check` for the five books.
3. The manual's remaining TODO is the library page's portrait, deliberately out of scope.
4. Land the two PRs (#1, #31). Nothing else is unpushed.

---

## 7. Commands used most

```bash
K=~/GitHub/kwik5-CLI/kwik          # kwik is not on PATH

$K book list | $K asset check <book> | $K layer list --book <book>
$K run                             # skin comes from defaults; see §5
$K screenshot .                    # .kwik/logs/screenshot.png (size != content size)
$K interact list | $K interact send <layer>
$K script run create_layered_psd <yaml> <out.psd>     # PSD + its png/<layer>.png, at @4x
$K script run --script Scripts/editor_skin.py editor_skin   # the 960x640 window

python3 Scripts/cut_plates.py Photoshop/bookTOC/png Solar2D/App/bookTOC/assets/images/textLabels [layer …]
python3 Scripts/library_filter_layers.py             # the filter bar's 5 layers + images
python3 BookServer/pack_assets.py bookFree bookOne
python3 -m http.server 8080 --directory BookServer

# screenshots: `kwik screenshot` is not 1:1, capture the window instead
WID=$(swift /tmp/wins.swift | grep "Kwik Editor Bookstore" | head -1 | cut -d' ' -f1)
screencapture -x -o -l$WID shot.png

cd ~/GitHub/kwik5-document && python3 scripts/check-docs.py && hugo -d /tmp/x
```

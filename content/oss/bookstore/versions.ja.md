---
title: Book Versions
weight: 8
aliases:
  - "/advanced/bookstore/versions/"
translation: pending
translation_note: English body; Japanese pending
---

A book can be sold as **two or more language versions**: the reader pays once, then downloads the
assets for the language they want. The storefront lists one thumbnail per book *and* language, and
the purchase dialog is where the version is chosen.

`kwik5-sample-bookstore-i18n` is the versioned sibling of the store documented on
[Bookstore](../): the same bookstore, the same books, in English **and** Japanese. It is built the
same way — `kwik new`, then the draft's `Photoshop/bookshop_I18n` sources — as its own project, so
the two samples stay comparable: where `kwik5-sample-bookstore` has one library page, one dialog and
one app per book, this one has a page per language (`libraryEn.psd` / `libraryJP.psd`, `dialogEn.psd`
/ `dialogJP.psd`) and a book app per book *and* language (`book01en`, `book01jp`, `book02en`,
`book02jp`).

  * book01en, book01jp — “Book 01”, free
  * book02en, book02jp — “Book 02”, paid

---
## Step by step

Ten steps from an empty folder to a versioned store. Each names the section below that shows the file
in full.

1. **Make the project.** `kwik new kwik5-sample-bookstore-i18n` (the template), then `kwik install` so
   `Solar2D/lua_modules/kwiksher/` matches the CLI's plugin. This is its own project, not a mode of
   the single-language sample: two library pages, two dialogs, four book apps.
2. **Decide the books and the languages.** Here: `book01` (free) and `book02` (paid), each in
   English and Japanese — so four book apps, `book01en`, `book01jp`, `book02en`, `book02jp`, and two
   languages for the TOC pages. The language is part of the *book app name*, not a setting on one
   app: `book01en` and `book01jp` are separate books that happen to share a cover.
3. **Draw the pages.** In `Photoshop/bookTOC/` one PSD per language — `libraryEn.psd`,
   `libraryJP.psd`, `dialogEn.psd`, `dialogJP.psd` — and in `Photoshop/book01en/page1.psd` … one
   folder per book app. Every layer the store has to find is named after the book **and** its
   language: `book01_en`, `book01_jp`, `book02_en`, `book02_jp`, plus a `book01_en_Banner` for the
   "New" badge the marker draws over.
4. **Export and check.** Run the UXP exporter on each PSD (or `kwik script run create_layered_psd`
   for a page authored as a layer list). Confirm with
   `kwik layer list --book bookTOC` — `libraryEn` must list `book01_en`, `book01_jp`, … and
   `kwik book list` must show the five books, the TOC with four pages.
5. **Fill the model.** `Solar2D/App/bookstore.lua` requires `components.bookstore.index` **first**
   (it writes its own example config onto the shared model), then sets `model.TOC = "bookTOC"`, the
   per-language lookup tables, and one `model.books` entry per book app:

   ```lua
   model.LIBRARY_PAGES = { en = "components.libraryEn", jp = "components.libraryJP" }
   model.DIALOG_PAGES  = { en = "components.dialogEn",  jp = "components.dialogJP"  }
   model.books = {
     book01en = { name = "book01en", versions = {}, isFree = true, isDownloadable = true,
                  isOnlineImg = true, image = "App/book01en/assets/images/page1/bg.png",
                  titles = { en = "Book 01", jp = "Book 01" },
                  descriptions = { en = "…", jp = "…" },
                  productNames = { apple = "…book01en", google = "…book01en", amazon = "…book01en" } },
     -- book01jp, book02en, book02jp the same shape
   }
   ```

   The key is the language code (`en`, `jp`), not `""` — the single-language sample's `""` key is
   only there because `env.lang` is empty in that project.
6. **Point the app at one of them.** `Solar2D/main.lua`: `env.book = "bookTOC"`,
   `env.page = "libraryEn"`, `env.lang = "en"`. Under `env.mode == "development"` set
   `env.props.scale = 2` and `httpServer = true`; the pages compose into 1920×1280 PSD pixels, so a
   scale of 1 draws the whole page at half size in the middle of the editor window — which reads as a
   blank page, and is the single most confusing thing in this project.
7. **Give each language a page adapter.** The page model names the module: `page = { "bookstore" }`
   means `components/libraryEn/page/bookstore.lua`. Two languages, two adapters — they are identical
   apart from the `lang` they pass on.
8. **Pack the bookshop.** `kwik bookserver pack book01en book01jp book02en book02jp` (no
   names packs every app with an `assets/` folder), then serve it:
   `python3 -m http.server 8080 --directory BookServer`. `model.URL` must end in
   `/bookshop/`, and every archive inside the zips must be rooted at its page
   (`page1/bg.png`, not `bg.png`) or the runtime cannot move the assets into
   `Application Support/<book>/`.
9. **Run it.** `kwik run` → `libraryEn` shows one thumbnail per book and language; tapping one opens
   the purchase dialog where the version is chosen; `env.lang = "jp"` flips the TOC to `libraryJP`
   (`復元` / `購入` / `ダウンロード`).
10. **Verify before shipping.** `kwik book list`, `kwik asset check bookTOC` (and each book),
    `kwik run` with no Lua error, one download through the dialog, and `curl -s
    http://localhost:8080/bookshop/book01en/assets.json`.

---
## In the Simulator

The pages above are PSD composites. These are the same screens, running (`kwik run`, development
mode, 960×640 editor window):

English library — `env.lang = "en"`, one thumbnail per book **and** language:

{{<img src="./img/kwik5-i18n-library-en-running.png" width="900" class="popup-image">}}

Japanese library — `env.lang = "jp"`; the plates come from `libraryJP.psd` (`復元`, `購入`,
`ダウンロード`, `取得中…`, `保存済`):

{{<img src="./img/kwik5-i18n-library-jp-running.png" width="900" class="popup-image">}}

The purchase dialog, English and Japanese — `Purchase` plus the version list (`English` /
`Japanese`); the same page module draws both, the plate set decides the language:

{{<img src="./img/kwik5-i18n-dialog-en-running.png" width="450" class="popup-image">}}
{{<img src="./img/kwik5-i18n-dialog-jp-running.png" width="450" class="popup-image">}}

A book app of its own — `book01en`, `page1` (the placeholder page of this sample):

{{<img src="./img/kwik5-i18n-book01en-page1.png" width="900" class="popup-image">}}

---
## Not in this sample yet

It runs, and it is deliberately **not** feature-complete against
[single-language sample](../). What is missing, all of it glue that the other project carries:

| feature | what is absent here |
| --- | --- |
| **Library status line** | `libraryEn.psd` / `libraryJP.psd` have no `statusTxt` layer, so `bookstoreStatus.statusLine()` — present in `App/bookstoreStatus.lua` — has nothing to fill. |
| **`booleans()`, `downloadAll()`, `reconcile()`** | absent from `bookstoreStatus.lua`. Downloads go through the purchase dialog only: there is no "fetch everything paid for", and no repair of the asset record a download leaves behind (which reads as `update` for ever and is skipped by `pending()`). |
| **Table view** | no `table.lua` page model, no `components/table/*` adapter, no `assets/images/table/*` plates. |
| **Cut scene** | no `cutscene.lua`, no `components/cutscene/*`, no `page_custscene.psd` — and no `App/bookstoreNav.lua`, so a book is only opened by the store's own `changeThisMug` path, without the `gotoPage` the switch needs. |
| **Library filter** | All / Downloaded / Not purchased is not implemented: neither library PSD has a filter bar and there is no `App/bookstoreFilter.lua`. The store's own `filter` argument is carried but never read. |
| **Scroll view** | no `App/bookstoreScroll.lua`; with four covers the grid fits, so nothing scrolls. |
| **Editor window** | no `Scripts/editor_skin.py`, so it opens in whichever Kwik skin is selected — and both installed Kwik skins are mislabelled (see [Simulator]({{% relref "simulator.md" %}})). |
| **Plate tooling** | no `Scripts/cut_plates.py` (a PSD build cut into `assets/images/<page>/` at @1x/@2x/@4x) and no `Scripts/library_filter_layers.py`. |
| **Architecture notes** | no `docs/BOOKSTORE.md` — the page that says which half of the store is project source and which is plugin bytecode. `ISSUES.md` in the project covers the defects instead. |

The same list is at the top of the project's `README.md`, so it is visible to anyone who opens the
repository rather than the manual.

---
## Photoshop

```
Photoshop
 ├── bookTOC
 │   ├── libraryEn.psd    bg, dummy, book01_en, book01_jp, book02_en, book02_jp,
 │   ├── libraryJP.psd    book01_en_Banner … book02_jp_Banner, restoreBtn,
 │   │                    purchaseBtn, savingTxt, savedBtn, downloadBtn
 │   ├── dialogEn.psd     bg, book01_en/_jp, book02_en/_jp, version buttons,
 │   └── dialogJP.psd     purchaseBtn, savedBtn, savingTxt, downloadBtn,
 │                        infoTxt, hideOverlayBtn
 ├── book01en  page1.psd  page2.psd        bg, title, gotoBtn
 ├── book01jp  page1.psd  page2.psd        (+ page2: gotoTOC, gotoTitle,
 ├── book02en  page1.psd  page2.psd            gotoNextBook, gotoPreviousBook)
 └── book02jp  page1.psd  page2.psd
```

English library — one thumbnail per book per language (`book01_en`, `book01_jp`, **New** badges),
with the same `restoreBtn` / `purchaseBtn` / `savedBtn` / `savingTxt` / `downloadBtn` plates:

{{<img src="./img/kwik5-i18n-library-en.png" width="900" class="popup-image">}}

Japanese library — the same page for `env.lang = "jp"` (`復元` = restore, `購入` = purchase,
`ダウンロード` = download, `取得中…` = downloading, `保存済` = saved):

{{<img src="./img/kwik5-i18n-library-jp.png" width="900" class="popup-image">}}

Purchase dialog, English and Japanese — the version list (`英語` / `日本語`) is what the library's
two thumbnails lead to:

{{<img src="./img/kwik5-i18n-dialog-en.png" width="450" class="popup-image">}}
{{<img src="./img/kwik5-i18n-dialog-jp.png" width="450" class="popup-image">}}

---
## Solar2D

The page model is unchanged; what changes is *which* page module each language names, and that the
books declare their versions.

- `Solar2D/main.lua` — start on the English library, and make `en` the language the store reads

  ```lua
  env.book = "bookTOC"
  env.page = "libraryEn"
  env.lang = "en"
  ```

- `Solar2D/App/bookTOC/index.lua` — one scene per language page

  ```lua
  local scenes = {
    "libraryEn",
    "libraryJP",
    "dialogEn",
    "dialogJP",
  }
  return scenes
  ```

- `Solar2D/App/bookstore.lua` — `versions` on each book, one page module per language

  ```lua
  model.TOC = "bookTOC"
  model.LIBRARY_PAGES = { en = "components.libraryEn", jp = "components.libraryJP", [""] = "components.libraryEn" }
  model.DIALOG_PAGES  = { en = "components.dialogEn",  jp = "components.dialogJP",  [""] = "components.dialogEn" }

  model.books = {
    book01 = {
      name = "book01",
      versions = { "en", "jp" },
      titles = { en = "Book 01", jp = "ブック 01", [""] = "Book 01" },
      descriptions = { en = "The free book", jp = "無料の本", [""] = "The free book" },
      isFree = true,
      isOnlineImg = true,
      isDownloadable = true,
      image = "App/book01en/assets/images/page1/bg.png",
      productNames = { apple = "book01", google = "book01", amazon = "book01" },
    },
    -- book02 the same, isFree = false
  }
  ```

  With `versions` set, the store looks up `sceneGroup[<book>_<lang>]` (the `book01_en` layers above)
  instead of `<book>Icon`, and requests `<URL><book><lang>/assets.json` — `bookshop/book01en/`.

---
## BookServer

One folder per book **and** language, because the language is part of the URL the store fetches.
The CLI packs it, and the zips it writes are what the store fetches:

```lua
command.setServerFolder("bookshop", "BookServer")

local books = {
    {project = "book01en", serverFolder = "book01en"},
    {project = "book01jp", serverFolder = "book01jp"},
    {project = "book02en", serverFolder = "book02en"},
    {project = "book02jp", serverFolder = "book02jp"},
}

local onLineImages = {
  {project = "book01en", serverFolder = "book01en", image = "assets/images/page1/bg@4x.png"},
  {project = "book01jp", serverFolder = "book01jp", image = "assets/images/page1/bg@4x.png"},
  {project = "book02en", serverFolder = "book02en", image = "assets/images/page1/bg@4x.png"},
  {project = "book02jp", serverFolder = "book02jp", image = "assets/images/page1/bg@4x.png"},
}
```

`command.setOnlineImage(...)` is what copies the book's `page1/bg@4x.png` to
`bookshop/<serverFolder>/bg.png` — the thumbnail the storefront requests. It is enabled in this
project's `main.lua` (the shipped draft had the loop commented out).

The CLI writes that tree, without the Simulator:

```bash
kwik bookserver pack book01en book01jp book02en book02jp
python3 -m http.server 8080 --directory BookServer
curl -s http://localhost:8080/bookshop/book01en/assets.json
```

  - bookshop/book01en/assets.json, `images/page1.zip`, `page2.zip`, `audios/*.zip`, `bg.png`
  - bookshop/book01jp/, bookshop/book02en/, bookshop/book02jp/ — the same shape

---
## Verified

```bash
kwik book list                 # bookTOC: libraryEn, libraryJP, dialogEn, dialogJP
                               # book01en/book01jp/book02en/book02jp: page1, page2
kwik asset check bookTOC       # ok, model.lua is consistent with the code and the files
kwik run                       # libraryEn, bookstore init, MainMap.ThumbnailDisplayed
kwik interact send book02_en   # MainMap.DisplayingDialog → the version dialog
```

With `BookServer` served on :8080 the run log shows no failed requests and no Lua errors.

---
## Use case memo

* the reader cannot open a book straight from a thumbnail: tapping the icon opens the dialog, and
  the version is chosen there
* when the purchase completes, the reader clicks the version's download button to fetch that
  language's asset zip from the Book server
* `kwik5-sample-bookstore` (the single-language sample) keeps one `purchaseBtn` in the library;
  a versioned store like this one uses the dialog's version buttons instead

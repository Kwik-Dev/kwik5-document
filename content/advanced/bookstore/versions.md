---
title: Book Versions
weight: 8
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
`BookServer/compress_assets/main.lua` in this sample:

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

The same tree can be written without the Simulator:

```bash
python3 BookServer/pack_assets.py book01en book01jp book02en book02jp
python3 -m http.server 8080 --directory BookServer
curl -s http://localhost:8080/bookshop/book01en/assets.json
```

  - bookshop/book01en/assets.json, `images/page1.zip`, `page2.zip`, `audios/*.zip`, `bg.png`
  - bookshop/book01jp/, bookshop/book02en/, bookshop/book02jp/ — the same shape

---
## The library page's blank sheet — solved

The i18n sample's library page used to draw as a white sheet with one stray cyan block: the scene was
reached (`libraryEn onInit`, `bookstore init`, `MainMap.ThumbnailDisplayed`) and no Lua error was
raised, but nothing else appeared.

It was the **editor scale**, not the page. `Solar2D/main.lua` set `scale = 1` in its development
`env.props`, where the single-language sample sets `scale = 2`; the pages compose into 1920x1280 PSD
pixels, i.e. 480x320 content, so with `scale = 1` the page is drawn at half size in the middle of the
editor window — and in the 590x960 portrait window the earlier session was using, at half size *and*
clipped. With `scale = 2` it renders as `libraryEn.psd` designs it:

<img src="./img/kwik5-i18n-library-en-running.png" width="900" class="popup-image">

A probe on both projects confirmed the geometry was never at fault: for the same 457x227 plate at PSD
(431.5, 226.5) each creates `114.25 x 56.75 @ (347.875, 216.625)` — PSD / 4, plus the half-window
offset that centres the page. What still differs from the PSD is the preview's rendering of the pale
`New` banners and the store positioning the Saving…/Saved/Purchase/Download plates itself instead of
leaving them inside the `dummy` block. The i18n project's `ISSUES.md` (`i18n-1`) carries the details.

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

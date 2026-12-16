---
title: Simulator
weight: 6
aliases:
  - "/advanced/bookstore/simulator/"
translation: pending
translation_note: English body; Japanese pending
---

Simulator & Device Build

## Run with Simulator
* `kwik run` on this project loads `Solar2D/main.lua` with `env.book = "bookTOC"`, `env.page = "library"`; tapping a book icon opens the purchase dialog (the IAP overlay).
* Files > Show Project Sandbox, you find downloaded zip and bg.png.
* If you want to refresh the state beginning, delete the files from the Sandbox folders. TemporaryFiles must be cleared because the files from Internet are cached there.

## Build for device

After everything works in the Simulator, two different things get their real values, depending on
which store the project uses:

**This sample — the bookstore.** The knobs are in `Solar2D/App/bookstore.lua`, not in
`components/store/`:

* `model.debug = false` — the store's own flag; `true` also makes iap_badger complain on a device.
* `model.books[*].productNames` — the identifier registered for each book at Apple / Google / Amazon.
  A versioned store (see [Book Versions]({{% relref "versions.md" %}})) registers one product per book and the
  language is part of the download URL, not of the product ID.
* `model.URL` — point it at your own server, or the store will ask `localhost` for assets.

```lua
-- Solar2D/App/bookstore.lua
model.debug = false
model.URL = "https://example.com/bookshop/"

model.books = {
  bookFree = {
    name = "bookFree",
    versions = {},
    -- …
    productNames = { apple = "com.example.book.bookFree", google = "com.example.book.bookFree", amazon = "com.example.book.bookFree" },
  },
}
```

The purchase path lives in the plugin (`controller/IAP.lua`), which this bookstore model drives; it
uses iap_badger with the catalogue built from `model.books`.

**A page-lock project — `Solar2D/components/store/`.** If the project unlocks *pages* instead of
selling books (`unlock = { product = … }` on a page, or a Buy Product interaction), the identifiers
and the iap_badger salt are project files and stay in `components/store/`:

* `Solar2D/components/store/model.lua` — `products.<key>.apple` / `.google` / `.amazon`, `salt`
  (change it for every shipping build: iap_badger hashes the inventory file with it, which is what
  stops an inventory copied from another device from granting content) and `debug = false`.
* `Solar2D/components/store/IAP.lua` — reads `catalogue`, `filename`, `salt` and `debugMode` out of
  `model.lua`; nothing to edit there for a device build.

```lua
-- Solar2D/components/store/model.lua
M.salt = "change-me-per-shipping-build"
M.debug = false

M.products = {
  page03 = {
    type = "non-consumable",
    apple  = "com.example.book.page03",
    google = "com.example.book.page03",
    amazon = "com.example.book.page03",
  },
}
```

A bookstore does not need that folder — the two purchase paths are different code
(`components.bookstore.controller.IAP` vs `components.store.IAP`) and only one of them is on.

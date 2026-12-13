---
title: Simulator
weight: 6
---

Simulator & Device Build

## Run with Simulator
* loading main.lua of BookShelfEmbedded with Corona Simulator, clicking purchase text will show up the IAP dialog
* Files > Show Project Sandbox, you find downloaded zip and bg.png.
* If you want to refresh the state beginning, delete the files from the Sandbox folders. TemporaryFiles must be cleared because the files from Internet are cached there.

## Build for device
After everything works in the Simulator, set the real product IDs and switch debug off. The store
is project code, so those are project files — `Solar2D/components/store/` in the project, not
`App/<book>/components/store/` as kwik4 had it:

* `Solar2D/components/store/model.lua`
* `Solar2D/components/store/IAP.lua`

`components/store/model.lua`
* `products.<key>.apple` / `.google` / `.amazon` — the identifiers registered for this build.
  Leave a store's ID out (or `nil`) if you do not sell there.
* `salt` — change it for every shipping build. iap_badger hashes the inventory file with it, which
  is what stops an inventory copied from another device from granting content.
* `debug` — `false` for a device build. `true` runs iap_badger in debug mode on a device as well,
  and it warns you with an alert at boot.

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

`components/store/IAP.lua`
* reads `catalogue`, `filename`, `salt` and `debugMode` straight out of `model.lua` — there is
  nothing to edit here for a device build. `IAP:init()` takes optional overrides if a project
  needs them.

```lua
-- Solar2D/components/store/IAP.lua (excerpt)
local opts = {
  catalogue      = catalogue(),          -- built from model.products
  filename       = model.filename,
  salt           = model.salt,
  failedListener = failedListener,
  cancelledListener = failedListener,
  debugMode      = model.debug,
}
badger.init(opts)
```

iap_badger does not write the inventory itself: every completed purchase or restore is handed back
to `IAP.lua`, which writes it under both `<product>` and kwik4's `unlock_<product>` spelling.

Selling a *page* — the product catalogue, the page lock (`unlock` in a page module) and the Buy /
Restore buttons — is the worked example in
[In-App Purchase](../../../tutorial/in_app_purchase.md), built on `kwik5-sample-actions`' `Page-IAP`
book and its `Scripts/verify-iap.sh`.

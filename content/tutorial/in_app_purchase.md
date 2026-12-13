---
title: In-App Purchase (page lock)
weight: 31
---

## In-App Purchase: sell a page

kwik4's tutorial
[Page Lock & Unlock with In App Purchase](https://kwiksher.com/doc/kwik_tutorial/page_controls/in_app_purchase/)
described four things: a Monetization tab of **Simple Unlock** products, a per-page **In-App
Unlock** property, `Buy Product` / `Restore Product` buttons, and two per-project files you edit on
device builds (`components/store/model.lua` and `components/store/IAP.lua`).

Kwik 5 has all four, with the catalogue and the lock written as tables instead of panels. This page
is the walkthrough; the reference for each action stays in
[Buy Product]({{% relref "/kwik_editor/actions/Interactions/monetization/buy_product" %}}) and
[Restore Products]({{% relref "/kwik_editor/actions/Interactions/monetization/restore_product" %}}).

**Available now:** the product catalogue, the page lock, both actions, the hiding Buy button, and the
sample below. **Decided, not built:** a Monetization *panel* in the editor — the catalogue is a file
you edit (see [why](#why-a-file-and-not-a-panel)).

The store is the stock Solar2D library [iap_badger](https://happymongoose.co.uk), which ships in
every project's `Solar2D/lua_modules`.

## The worked example

`kwik5-sample-actions` carries the **Page-IAP** book — three pages, a store, and a lock. Open that
project to follow along, or copy the three files below into your own.

| scene | role | commands |
| --- | --- | --- |
| `page01` | free page, `SHOP >` | `toShop` (gotoPage) |
| `page02` | the shop: `OPEN PAGE 3`, `BUY PAGE 3`, `RESTORE` | `toLocked`, `buyPage03` (purchase.buy), `restorePurchases` (purchase.restore) |
| `page03` | the sold page | `backToPage`; its model carries `unlock` |

The shop, before anything is bought:

{{<img src="./img/iap-01-shop.png" width="520" class="popup-image">}}

### 1. The products — `Solar2D/components/store/model.lua`

One entry per thing you sell. The key is what a page lock and a Buy Product action name; the three
strings are the IDs you create in App Store Connect, the Play Console and Amazon.

```lua
M.products = {
  page03 = {
    type = "non-consumable",
    apple  = "com.example.book.page03",
    google = "com.example.book.page03",
    amazon = "com.example.book.page03",
  },
}
```

The same file holds the inventory filename, the hash `salt`, `debug`, and the purchase/restore alert
texts. **Change `salt` for every shipping build**: it is the only thing that stops an inventory file
copied from another device from granting content.

### 2. Lock the page — `unlock` in the page module

`App/<book>/page03.lua`:

```lua
local scene = require('controller.scene').new(sceneName, {
    components = { ... },
    commands   = { "backToPage" },
    -- product: a key from components/store/model.lua
    -- redirect: where a reader who does not own it is sent
    -- delay: seconds the page stays on screen first (default 0.5)
    unlock = { product = "page03", redirect = "page02", delay = 0.6 },
})
```

After the page is on screen, `components/kwik/page_unlock.lua` asks the store whether `product` is
owned. If it is not, the reader is sent to `redirect` after `delay` seconds — the page is visible for
a moment, exactly as kwik4 behaved — or, with no `redirect` (or `hideGroup = true`), the page group is
hidden and nothing is shown at all.

`page03` itself carries nothing but its `BACK` button — the lock is not a picture of a padlock, it is
the rewind:

{{<img src="./img/iap-02-locked.png" width="520" class="popup-image">}}

Two failures are deliberately not fatal: a project that declares `unlock` without the store keeps its
page visible and prints one diagnosis, because trapping a reader behind a page they cannot buy is
worse than an unprotected page.

The editor renders this block from the page model (`models/<page>/index.json` carries the same
`unlock` table), so re-rendering the page keeps the lock.

### 3. The buttons

The two actions are the **Purchase** class, under *Interactions* in the action panel:

| Command | Parameters | Renders as |
| --- | --- | --- |
| Buy Product | `product` — a key from the catalogue | `AC.Purchase:buy("{{product}}")` |
| Restore Products | none | `AC.Purchase:restore()` |

In the editor the tool lists `Purchase` beside Button, canvas and Screenshot — those two commands
come from that one class:

{{<img src="./img/iap-ed-01-purchase-class.png" width="720" class="popup-image">}}

Selecting an action command opens its parameters. `buyPage03` is one command — `purchase.buy` — and
it takes one parameter:

{{<img src="./img/iap-ed-02-action-props.png" width="720" class="popup-image">}}

A button that offers the purchase has two properties of its own, on the button *interaction* (click
the layer, then the interaction panel) rather than on the command:

* `product` — the catalogue key it sells
* `buyProductHide` — `true` hides the button once that product is in the inventory

{{<img src="./img/iap-ed-03-button-props.png" width="720" class="popup-image">}}

They are written into the generated module inside `properties`, which is the table the interaction
panel lists, and `components/kwik/layer_button.lua` reads them from there. That is the whole
mechanism behind the shop losing its Buy button once the page is owned:

{{<img src="./img/iap-03-shop-bought.png" width="520" class="popup-image">}}

### 4. The other two project files

| File | What you edit |
| --- | --- |
| `model.lua` | the catalogue — product keys and store IDs |
| `IAP.lua` | `init`, `buy`, `restore`, `isUnlocked`; salt and `debug` come from `model.lua` |
| `view.lua` | the blocking spinner and the alerts |

`IAP.lua` is the only thing the plugin talks to (`components.store.IAP`), which is why these are
project files: the IDs and the salt are per project, per build.

`iap_badger` does **not** write the inventory itself — it hands each completed transaction to the
project. `IAP.lua` writes it twice, under `<product>` and under kwik4's `unlock_<product>`, because
kwik4 projects used both spellings; either one unlocks a page and hides a Buy button.

## Simulator, then device

On the Simulator `iap_badger` always runs in debug mode: a purchase shows an alert asking which store
response to fake (**Successful** / Cancelled / Failed), and a restore asks which restore response to
fake — pick *Restore products*. Nothing is charged and no store account is needed.

To watch the sample:

1. `kwik run .` with `env.book = "Page-IAP"` and `env.page = "page02"`.
2. Tap **BUY PAGE 3** → *Successful*. The spinner appears, the alert confirms, and **BUY PAGE 3**
   disappears.
3. Tap **OPEN PAGE 3** → `page03` stays.
4. Delete `kwik5-store.txt` from *Files → Show Project Sandbox* → **OPEN PAGE 3** rewinds to the shop;
   **RESTORE** → *Restore products* brings the page back.

Before shipping: set `debug = false` in `model.lua`, replace the product IDs, and change `salt`.

The same walkthrough, measured rather than clicked, is `Scripts/verify-iap.sh`:

```
store: IAP=loaded catalogue.page03=com.kwiksher.sample.page03 canMakePurchases=true PASS
lock rewind: current=page02 (want page02) PASS
buy hidden: buyBtn.alpha=0 (want 0) PASS
```

The purchase and restore *alerts* need a human, so the script drives the same inventory writes the
store's callbacks perform (`IAP:grant`, `IAP:simulateRestore`); the click-through above is the manual
half.

## Why a file and not a panel

kwik4 kept the products in an editor tab, and the salt and debug switch in a hand-edited Lua file —
two places for the same build, and the tutorial had to tell you to edit one of them on every device
build. The catalogue is now the file, so there is one place: `Solar2D/components/store/model.lua`.
Per-build values (store IDs, salt, `debug`) belong to the project anyway, which is what the panel
would have had to write into it.

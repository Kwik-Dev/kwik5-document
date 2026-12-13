---
title: Buy Product
weight: 10
summary: "Buy Product starts the purchase flow for a product."
---

Buy Product

starts the purchase flow for a product.

Parameters are:

* **product** — the product key from `Solar2D/components/store/model.lua`.

How it runs: the action renders `AC.Purchase:buy("{{product}}")`; `purchaseAction.lua` `M:buy(product)`
asks the project's `components/store/IAP.lua` to buy it. On the Simulator iap_badger runs in debug
mode and asks which store response to fake; on a device the real store is contacted.

Worth knowing:

* The class is offered under **Interactions → Purchase** in the action panel. It used to be
  commented out of `M.menu` in `resources/template/commands/model.lua`, which is why older projects
  never saw it.
* A purchase does not add itself to the inventory — iap_badger hands the completed transaction to
  the project, and `components/store/IAP.lua` writes it. Without that file the action prints a
  diagnosis and does nothing.
* To hide the buying button once the product is owned, set `product` and `buyProductHide` on the
  button interaction. See [In-App Purchase]({{% relref "/tutorial/in_app_purchase" %}}).

{{<img src="img/snapshot 0047.jpg" width="300">}}

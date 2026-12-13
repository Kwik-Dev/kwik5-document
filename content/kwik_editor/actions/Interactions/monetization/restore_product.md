---
title: Restore Products
weight: 20
summary: "Restore Products asks the store to restore purchases already made on the account."
---

Restore Products

asks the store to restore purchases already made on the account.

Parameters are:

* none used. The catalogue declares `_target`, but the renderer emits `AC.Purchase:restore()` and
  `purchaseAction.lua` `M:restore()` takes no argument — restore is account-wide, so the declared
  key never reaches the call.

How it runs: `M:restore()` asks the project's `components/store/IAP.lua` for
`restorePurchases` (or `restore`, whichever it defines), which calls iap_badger's restore. On the
Simulator, iap_badger asks which restore response to fake — choose **Restore products**. On a
device it contacts the store and hands every restored transaction back to the project, which
writes them into the inventory.

Worth knowing: the class is offered under **Interactions → Purchase** alongside
[Buy Product](buy_product.md); both used to be missing from the action panel. The products it can
restore are the non-consumables listed in `Solar2D/components/store/model.lua` — see
[In-App Purchase]({{% relref "/tutorial/in_app_purchase" %}}).

{{<img src="img/snapshot 0048.jpg" width="500">}}

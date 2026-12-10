---
title: Restore Products
weight: 20
summary: "Restore Products asks the store to restore purchases already made on the account."
---

Restore Products

asks the store to restore purchases already made on the account.

Parameters are:

* none used. The catalogue declares `_target`, but the renderer emits
  `AC.Purchase:restore()` and `purchaseAction.lua` `M:restore()` takes no argument — the
  declared key never reaches the call.

How it runs: `M:restore()` asks the store layer to restore transactions. Like
[Buy Product](buy_product.md), this command sits outside `M.menu`.

{{<img src="img/snapshot 0048.jpg" width="500">}}

---
title: Buy Product
weight: 10
summary: "Buy Product starts the purchase flow for a product."
---

Buy Product

starts the purchase flow for a product.

Parameters are:

* **product** — the product identifier the store knows.

How it runs: `AC.Purchase:buy("{{product}}")`; `purchaseAction.lua` `M:buy(product)` calls
into the store layer.

Worth knowing: `purchase` is **commented out of `M.menu`** in
`resources/template/commands/model.lua`, so this command is in `M.commands` but not part of
the editor's action categories — and the catalogue key used to be `_target`, now `product`,
which is what the template substitutes.

{{<img src="img/snapshot 0047.jpg" width="300">}}

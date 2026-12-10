---
title: Cancel Filter
weight: 40
summary: "Cancel Filter cancels a filter animation and removes the effect."
---

Cancel Filter

cancels a filter animation and removes the effect.

Parameters are:

* **target** — the filter layer (`_target`, `""`).

How it runs: `obj = UI.sceneGroup["{{target}}"]` then `AC.Filter:cancel(obj)`;
`filterAction.lua` `M:cancel(obj)` cancels the transition. The method name is `cancel`; an
earlier template spelled it `cancle`, which is why the action used to fail with
`attempt to call method 'cancle'`.

{{<img src="img/cancel-props.png" width="600">}}

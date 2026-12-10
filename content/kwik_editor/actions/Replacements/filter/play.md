---
title: Play Filter
weight: 10
summary: "Play Filter starts a filter layer's animation — the colour/filter effect applied over a layer."
---

Play Filter

starts a filter layer's animation — the colour/filter effect applied over a layer.

Parameters are:

* **target** — the filter layer (`_target`, `""`).

How it runs: `obj = UI.sceneGroup["{{target}}"]` then `AC.Filter:play(obj)`;
`filterAction.lua` `M:play(obj)` plays the transition the filter class attached to that layer
(`obj.proxy`).

{{<img src="img/play-props.png" width="600">}}

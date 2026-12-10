---
title: Pause Filter
weight: 20
summary: "Pause Filter pauses a filter animation without removing it."
---

Pause Filter

pauses a filter animation without removing it.

Parameters are:

* **target** — the filter layer (`_target`, `""`).

How it runs: `obj = UI.sceneGroup["{{target}}"]` then `AC.Filter:pause(obj)`;
`filterAction.lua` `M:pause(obj)` pauses the filter's transition.

{{<img src="img/pause-props.png" width="600">}}

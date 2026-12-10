---
title: Show/Hide
weight: 120
summary: "Show/Hide reveals or hides a layer, optionally with a fade, and optionally as a toggle."
---

Show/Hide

reveals or hides a layer, optionally with a fade, and optionally as a toggle.

Parameters are:

* **target** — the layer (`_target`, `""`);
* **hide** — `true`. `true` hides, `false` shows;
* **toggle** — `true`. Ignore a fixed direction and flip the layer's current state instead;
* **time** — `0`. Fade length;
* **delay** — `0`. Wait before the change.

How it runs: `obj = UI.sceneGroup["{{target}}"]` then
`AC.Layer:showHide(obj, {{hide}}, {{toggle}}, {{time}}, {{delay}})`; `layerAction.lua`
`M:showHide(obj, hide, toggle, time, delay)` builds the fade and schedules it. Note the
template's argument order is `hide, toggle, time, delay`, which differs from the catalogue's
alphabetical listing.

{{<img src="img/show_hide-props.png" width="600">}}

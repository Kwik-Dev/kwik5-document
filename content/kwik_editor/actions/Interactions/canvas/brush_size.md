---
title: Brush Size
weight: 20
summary: "Brush Size sets the stroke width the canvas draws with."
---

Brush Size

sets the stroke width the canvas draws with.

Parameters are:

* **size** — declared as `NIL` in the catalogue (an unspecified value, which `pairs()` hides);
  the renderer substitutes it unquoted, so it has to be a number when the action runs.

How it runs: `obj = UI.sceneGroup[UI.canvas]` then `AC.Canvas:brushSize(obj, {{size}})`;
`canvasAction.lua` `M:brushSize(canvas, size)` stores the width on the canvas.

{{<img src="img/brush_size-props.png" width="600">}}

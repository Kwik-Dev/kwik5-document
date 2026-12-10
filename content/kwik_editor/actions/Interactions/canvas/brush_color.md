---
title: Brush Color
weight: 10
summary: "Brush Color sets the colour the canvas draws with."
---

Brush Color

sets the colour the canvas draws with.

Parameters are:

* **color** — declared as `NIL` in the catalogue (an unspecified value, which `pairs()` hides),
  and the renderer uses it as a **table** of four numbers: `unpack({{color}})`, matching
  `canvasAction.lua:15` `M:brushColor(canvas, r, g, b, a)`.

How it runs: the template opens with `obj = UI.sceneGroup[UI.canvas]` and then calls
`AC.Canvas:brushColor(obj, unpack({1,1,1,1}))`. Two things to know: `UI.canvas` is nil unless
the canvas class has registered it, and `AC.Canvas:*` with a nil canvas terminates the
Simulator through the C bridge rather than raising a catchable Lua error (kwik5-plugin#44).

{{<img src="img/brush_color-props.png" width="600">}}

---
title: Undo
weight: 50
summary: "Undo removes the last stroke from the canvas."
---

Undo

removes the last stroke from the canvas.

Parameters are:

* none. The catalogue declares no keys; the renderer emits `AC.Canvas:undo(obj)`.

How it runs: `canvasAction.lua` `M:undo(canvas)` pops the canvas's undo stack. Like
[Erase Canvas](erase_canvas.md), the `obj` reference comes from the brush branch, so it has to
appear after a command that set it.

{{<img src="img/undo-props.png" width="600">}}

---
title: Redo
weight: 60
summary: "Redo re-applies the last stroke removed with [Undo](undo.md)."
---

Redo

re-applies the last stroke removed with [Undo](undo.md).

Parameters are:

* none. The catalogue declares no keys; the renderer emits `AC.Canvas:redo(obj)`.

How it runs: `canvasAction.lua` `M:redo(canvas)` moves the stroke back from the undone stack.
The `obj` reference comes from the brush branch, as with the other canvas fragments.

{{<img src="img/redo-props.png" width="600">}}

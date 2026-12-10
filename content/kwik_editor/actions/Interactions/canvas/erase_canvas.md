---
title: Erase Canvas
weight: 30
summary: "Erase Canvas removes what was drawn on the canvas."
---

Erase Canvas

removes what was drawn on the canvas.

Parameters are:

* none. The catalogue declares no keys for `canvas.erase`, and the renderer emits
  `AC.Canvas:erase(obj)` with no substitution.

How it runs: `canvasAction.lua` `M:erase(canvas)` clears the canvas. The `obj` the line uses is
assigned by the *brush* branch (`obj = UI.sceneGroup[UI.canvas]`), so this command is a
fragment: in an action list it must follow a command that established `obj`, or the reference
is nil.

{{<img src="img/erase_canvas-props.png" width="600">}}

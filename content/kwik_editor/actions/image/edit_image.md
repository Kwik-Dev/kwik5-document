---
title: Edit Image
weight: 40
summary: "Edit Image changes an image layer's geometry at run time — position, size, scale and rotation — instead of letting the animation system move it."
---

Edit Image

changes an image layer's geometry at run time — position, size, scale and rotation — instead
of letting the animation system move it.

Parameters are:

* **target** — the image layer (`_target`, `""`), looked up in `UI.sceneGroup`;
* **x**, **y** — position;
* **width**, **height** — size;
* **x scale**, **y scale** — scale factors;
* **rotation** — degrees.

How it runs: `obj = UI.sceneGroup["{{target}}"]` then
`AC.Image:edit(obj, {{x}}, {{y}}, {{width}}, {{height}}, {{xScale}}, {{yScale}},
{{rotation}})`, and `imageAction.lua` `M:edit(obj, x, y, width, height, xScale, yScale,
rotation)` applies them. The catalogue types all seven numbers as empty strings; the renderer
substitutes them unquoted, so an unset field is a syntax error rather than a default.

{{<img src="img/edit_image-props.png" width="600">}}

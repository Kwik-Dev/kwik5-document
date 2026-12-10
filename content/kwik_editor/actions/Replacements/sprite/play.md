---
title: Play Sprite
weight: 10
summary: "Play Sprite plays a sprite-sheet animation on a layer."
---

Play Sprite

plays a sprite-sheet animation on a layer.

Parameters are:

* **target** — the layer carrying the sheet (`_target`, `""`). The template appends `_sprite`,
  so the object it looks up is `UI.sceneGroup[<name>_sprite]` — the name the spritesheet class
  registers;
* **sequence** — the sequence to play.

How it runs: `obj = UI.sceneGroup["{{target}}_sprite"]` then
`AC.Sprite:play(obj, "{{sequence}}")`; `spriteAction.lua` `M:play(obj, seq)` starts that
sequence.

{{<img src="img/play-props.png" width="600">}}

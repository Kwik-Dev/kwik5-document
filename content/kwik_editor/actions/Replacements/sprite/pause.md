---
title: Pause Sprite
weight: 20
summary: "Pause Sprite pauses the running sprite-sheet animation."
---

Pause Sprite

pauses the running sprite-sheet animation.

Parameters are:

* **target** — the layer carrying the sheet (`_target`, `""`), resolved as
  `UI.sceneGroup[<name>_sprite]`.

How it runs: `obj = UI.sceneGroup["{{target}}_sprite"]` then `AC.Sprite:pause(obj)`;
`spriteAction.lua` `M:pause(obj)` pauses the sprite.

{{<img src="img/pause-props.png" width="600">}}

---
title: Pause Animation
weight: 20
summary: "Pause Animation stops an animation where it is, keeping its position so [Resume Animation](resume.md) can continue from there."
---

Pause Animation

stops an animation where it is, keeping its position so [Resume Animation](resume.md) can
continue from there.

Parameters are:

* **target** — the animation to pause (`_target` in the catalogue, `""`). The value is the
  name the class registered, `<layer>_<class>`, not the layer's own name.

How it runs: `obj = UI.animations["{{target}}"]` then `AC.Animation:pause(obj)`
(`pageX/actionX.lua`), and `animationAction.lua` `M:pause(anim)` calls `anim:pause()`.

Known issue: the animation object the `linear` class registers answers `play`, `resume`,
`playRandom` and `playSequential` but has no `pause`, so this action raises
`attempt to call method 'pause' (a nil value)` (kwik5-plugin#44).

{{<img src="img/pause-props.png" width="600">}}

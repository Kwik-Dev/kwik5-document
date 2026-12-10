---
title: Play Animation
weight: 10
summary: "Play Animation starts an animation from its beginning — the counterpart of [Resume Animation](resume.md), which continues from wherever the animation was paused."
---

Play Animation

starts an animation from its beginning — the counterpart of [Resume Animation](resume.md),
which continues from wherever the animation was paused.

Parameters are:

* **target** — the animation to play (`_target`, `""`), named as the class registered it
  (`<layer>_<class>`).

How it runs: `obj = UI.animations["{{target}}"]` then `AC.Animation:play(obj)`;
`animationAction.lua` `M:play(anim)` restarts whatever the animation holds — `anim.from` for
a transition, `anim.to` for a plain tween — from `0`.

{{<img src="img/play-props.png" width="600">}}

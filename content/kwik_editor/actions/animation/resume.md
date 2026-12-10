---
title: Resume Animation
weight: 30
summary: "Resume Animation continues a paused animation from the point it stopped at."
---

Resume Animation

continues a paused animation from the point it stopped at.

Parameters are:

* **target** — the animation to resume (`_target`, `""`), named as the class registered it.

How it runs: `obj = UI.animations["{{target}}"]` then `AC.Animation:resume(obj)`;
`animationAction.lua` `M:resume(anim)` calls `anim:resume()` for a transition, or
`anim.to:play()` for a tween.

{{<img src="img/resume-props.png" width="600">}}

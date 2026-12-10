---
title: Play Random
weight: 40
summary: "Play Random picks one animation out of a filtered list and plays it, so a scene can vary each time it is entered."
---

Play Random

picks one animation out of a filtered list and plays it, so a scene can vary each time it is
entered.

Parameters are:

* **filter** — `""`. Only animations whose name contains this text are candidates; empty
  means any animation on the page;
* **play once** — `true`. Play the chosen animation once rather than looping it.

How it runs: `AC.Animation:playRandom(UI, {{playOnce}}, "{{filter}}")`
(`pageX/actionX.lua`); `animationAction.lua` `M:playRandom(UI, playOnce, filter)` collects
the candidates from `UI.animations`, drops the ones already played (`UI.playedAnimations`)
and starts one of the rest.

The catalogue calls this command `animation.playRandom`; this page keeps the older title.

{{<img src="img/random-props.png" width="600">}}

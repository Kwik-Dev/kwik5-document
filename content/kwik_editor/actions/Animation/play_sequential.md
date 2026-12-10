---
title: Play Sequential
weight: 50
summary: "Play Sequential plays the page's animations one after another — the list of animatable objects is walked in order and each one starts as the previous finishes, so a scene can be…"
---

Play Sequential

plays the page's animations one after another — the list of animatable objects is walked in
order and each one starts as the previous finishes, so a scene can be choreographed without
separate timers.

Parameters are:

* **filter** — `""`. Only animations whose name contains this text are queued; empty means
  every animation on the page;
* **play once** — `true`. Play the sequence a single time instead of looping it.

How it runs: the renderer substitutes both values straight through —
`AC.Animation:playSequential(UI, {{playOnce}}, "{{filter}}")` (`pageX/actionX.lua`) — and
`animationAction.lua` `M:playSequential(UI, playOnce, filter)` collects the candidates from
`UI.animations` and tracks what has already run in `UI.playedAnimations`. Catalogue and
template agree for this command.

{{<img src="img/play_sequential-props.png" width="600">}}

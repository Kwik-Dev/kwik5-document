---
title: Pause Timer
weight: 20
summary: "Pause Timer pauses a running timer without destroying it, so [Resume Timer](resume.md) can continue it."
---

Pause Timer

pauses a running timer without destroying it, so [Resume Timer](resume.md) can continue it.

Parameters are:

* **target** — the timer's **name** (`_target`, `""`), as given to [Create Timer](create.md).

How it runs: `obj = UI.timers["{{target}}"]` then `AC.Timer:pause(obj)`;
`timerAction.lua` `M:pause(obj)` calls `timer.pause(obj)`. If the page never created that
timer, `obj` is nil and the action fails with
`timer.pause(): invalid timerId or tag`.

{{<img src="img/pause-props.png" width="600">}}

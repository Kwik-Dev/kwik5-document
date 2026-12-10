---
title: Create Timer
weight: 10
summary: "Create Timer registers a named timer that fires once or repeatedly; the other timer actions address it by that name."
---

Create Timer

registers a named timer that fires once or repeatedly; the other timer actions address it by
that name.

Parameters are:

* **name** — `""`. The timer's name. It is what [Pause Timer](pause.md), [Resume Timer](resume.md)
  and [Cancel Timer](cancel.md) look up in `UI.timers`, and the page's model should list it in
  `timers`;
* **delay** — `""`. Delay in seconds before the timer first fires;
* **loop** — `0`. How many times it repeats (`0` = once);
* **auto play** — `true`. Start immediately instead of waiting for
  [Resume Timer](resume.md);
* **on complete** — `""`. Event name dispatched when the timer fires.

How it runs: `AC.Timer:create(UI, "{{name}}", {{delay}}, {{loop}}, {{autoPlay}},
"{{onComplete}}")`; `timerAction.lua` `M:create(UI, name, delay, loop, autoPlay, onComplete)`
calls `timer.performWithDelay` and stores the handle as `UI.timers[name]`.

The catalogue types `delay` as a string; `M:create` multiplies it by 1000, so a string will
raise rather than convert.

{{<img src="img/create-props.png" width="600">}}

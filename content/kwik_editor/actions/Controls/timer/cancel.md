---
title: Cancel Timer
weight: 40
summary: "Cancel Timer stops a timer and removes it — unlike [Pause Timer](pause.md), it cannot be resumed afterwards."
---

Cancel Timer

stops a timer and removes it — unlike [Pause Timer](pause.md), it cannot be resumed afterwards.

Parameters are:

* **target** — the timer's name (`_target`, `""`).

How it runs: `obj = UI.timers["{{target}}"]` then `AC.Timer:cancel(obj)`;
`timerAction.lua` `M:cancel(obj)` calls `timer.cancel(obj)`.

{{<img src="img/cancel-props.png" width="600">}}

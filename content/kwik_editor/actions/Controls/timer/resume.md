---
title: Resume Timer
weight: 30
summary: "Resume Timer continues a timer paused with [Pause Timer](pause.md)."
---

Resume Timer

continues a timer paused with [Pause Timer](pause.md).

Parameters are:

* **target** — the timer's name (`_target`, `""`).

How it runs: `obj = UI.timers["{{target}}"]` then `AC.Timer:resume(obj)`;
`timerAction.lua` `M:resume(obj)` calls `timer.resume(obj)`.

{{<img src="img/resume-props.png" width="600">}}

---
title: Stop Multiplier
weight: 20
summary: "Stop Multiplier stops both multiplier timers of a layer."
---

Stop Multiplier

stops both multiplier timers of a layer.

Parameters are:

* **target** — the multiplier layer (`_target`, `""`), whose two timers are
  `UI.timers[<name>__multiplier0]` and `…1`.

How it runs: the template stops each in turn —
`obj = UI.timers["{{target}}__multiplier0"]` / `AC.Multiplier:stop(obj)`, then `…1`;
`multiplierAction.lua` `M:stop(obj)` stops that timer.

{{<img src="img/stop-props.png" width="600">}}

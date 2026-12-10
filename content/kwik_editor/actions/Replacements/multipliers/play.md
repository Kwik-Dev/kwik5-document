---
title: Play Multiplier
weight: 10
summary: "Play Multiplier starts the multiplier timers attached to a layer — the timers that scale a value over time."
---

Play Multiplier

starts the multiplier timers attached to a layer — the timers that scale a value over time.

Parameters are:

* **target** — the multiplier layer (`_target`, `""`). The class registers two timers,
  `UI.timers[<name>__multiplier0]` and `…1`, and both are started.

How it runs: the template emits both lookups and both calls —
`obj = UI.timers["{{target}}__multiplier0"]` / `AC.Multiplier:play(obj)`, then the same for
`__multiplier1`; `multiplierAction.lua` `M:play(obj)` starts that timer.

{{<img src="img/play-props.png" width="600">}}

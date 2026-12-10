---
title: Stop Countdown
weight: 30
summary: "Stop Countdown stops a running countdown and leaves it where it is, unlike [Reset](reset.md)."
---

Stop Countdown

stops a running countdown and leaves it where it is, unlike [Reset](reset.md).

Parameters are:

* **target** — the counter's name (`_target`, `""`).

How it runs: `obj = UI.timers["{{target}}__counter"]` then `AC.Countdown:stop(obj)`;
`countdownAction.lua` `M:stop(obj)` cancels that timer.

{{<img src="img/stop-props.png" width="600">}}

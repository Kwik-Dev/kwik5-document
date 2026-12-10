---
title: Play Countdown
weight: 10
summary: "Play Countdown runs a countdown timer that was created for the page."
---

Play Countdown

runs a countdown timer that was created for the page.

Parameters are:

* **target** — the counter's name (`_target`, `""`). The counter itself is the timer the
  class registered as `UI.timers[<name>__counter]`.

How it runs: `obj = UI.timers["{{target}}__counter"]` then `AC.Countdown:play(obj)`;
`countdownAction.lua` `M:play(obj)` starts it. Pair it with [Reset](reset.md) and
[Stop](stop.md).

{{<img src="img/play-props.png" width="600">}}

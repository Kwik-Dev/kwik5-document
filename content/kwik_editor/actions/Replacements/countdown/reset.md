---
title: Reset Countdown
weight: 20
summary: "Reset Countdown puts a countdown back to its starting value, so the same timer can run again on a later page or after a retry."
---

Reset Countdown

puts a countdown back to its starting value, so the same timer can run again on a later page
or after a retry.

Parameters are:

* **target** — the counter's name (`_target` in the catalogue, `""`). The counter itself is
  the timer `create` registered as `UI.timers[<name>__counter]`.

How it runs: `AC.Countdown:reset(UI, "{{target}}")`, and `countdownAction.lua`
`M:reset(UI, target)` requires the counter's own layer module
(`…components.<page>.layers.<target>_counter`) and calls `destory` / `create` / `didShow` on
it. The catalogue and the template now agree on `(UI, target)`; earlier versions passed a
timer object instead, which could never work.

{{<img src="img/reset-props.png" width="600">}}

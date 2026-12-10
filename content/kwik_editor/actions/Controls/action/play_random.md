---
title: Play Random
weight: 90
summary: "Play Random runs one action command chosen at random from a filtered list."
---

Play Random

runs one action command chosen at random from a filtered list.

Parameters are:

* **filter** — `""`. Only actions whose name contains this text are candidates;
* **play once** — `true`. Run the chosen action once instead of repeating the choice.

How it runs: `AC.Action:playRandom(UI, {{playOnce}}, "{{filter}}")`; `actionAction.lua`
`M:playRandom(UI, playOnce, filter)` collects the page's commands
(`UI.scene:getCommands()`), filters them and runs one.

{{<img src="img/play_random-props.png" width="600">}}

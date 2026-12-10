---
title: Play Action Sequential
weight: 100
summary: "Play Action Sequential runs the page's action commands one at a time, in order, instead of all at once — a scripted sequence of actions rather than a single trigger."
---

Play Action Sequential

runs the page's action commands one at a time, in order, instead of all at once — a scripted
sequence of actions rather than a single trigger.

Parameters are:

* **filter** — `""`. Only actions whose name contains this text are queued;
* **play once** — `true`. Run the sequence once rather than repeating it.

How it runs: `AC.Action:playSequential(UI, {{playOnce}}, "{{filter}}")`; `actionAction.lua`
`M:playSequential(UI, playOnce, filter)` asks the scene for its commands
(`UI.scene:getCommands()`) and tracks played ones in `UI.playedActions`. Catalogue and
template agree.

{{<img src="img/play_sequential-props.png" width="600">}}

---
title: Play Action
weight: 70
summary: "Play Action runs another action command by name, which is how one action triggers a chain without duplicating it."
---

Play Action

runs another action command by name, which is how one action triggers a chain without
duplicating it.

Parameters are:

* **target** — the action to run (`_target` in the catalogue, `""`);
* **params** — `""`. Argument passed through to that action.

How it runs: `AC.Action:play(UI, "{{target}}", "{{params}}")`; `actionAction.lua`
`M:play(UI, name, params)` looks the named command up in the scene and executes it.

Catalogue and template disagree on the target key: the catalogue declares `_target`, the
renderer substitutes `{{target}}` (`pageX/actionX.lua`). The generated module therefore
carries an empty name unless the model stores `target` as well — the same `_target` versus
`{{target}}` mismatch that affects several commands.

{{<img src="img/play_action-props.png" width="600">}}

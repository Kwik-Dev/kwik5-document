---
title: Enable Or Disable Button
weight: 50
summary: "Enable or Disable Button turns a button on or off, and optionally flips it, so a page can gate its own controls."
---

Enable or Disable Button

turns a button on or off, and optionally flips it, so a page can gate its own controls.

Parameters are:

* **target** — the button layer (`_target`, `""`);
* **enable** — `true`. `true` enables, `false` disables;
* **toggle** — `true`. Flip the current state instead of setting one.

How it runs: `obj = UI.sceneGroup["{{target}}"]` then
`AC.Button:enableDisableButton(obj, {{enable}}, {{toggle}})`; `buttonAction.lua`
`M:enableDisableButton(obj, enable, toggle)` updates the button's `enabled` flag and redraws
it dimmed when disabled.

{{<img src="img/enable_disable_button-props.png" width="600">}}

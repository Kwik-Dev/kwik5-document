---
title: Edit Variable
weight: 10
summary: "Edit Variable changes a page variable and rewrites every dynamic text bound to it."
---

Edit Variable

changes a page variable and rewrites every dynamic text bound to it.

Parameters are:

* **target** — the variable's name (`_target`, `""`);
* **value** — `""`. The new value, or the body of a function when the value type is
  `function`;
* **value type** — `""`. How the value is interpreted: `function`, `string`, or a number.

How it runs: the renderer branches on the value type and emits one of three calls —
`AC.Var:editVar(UI, "{{target}}", function(value) return {{value}} end)`,
`AC.Var:editVar(UI, "{{target}}", "{{value}}")`, or the numeric form;
`variableAction.lua` `M:editVar(UI, name, _value)` reads `UI:getVariable(name)`, applies the
new value, updates `UI.dynamictexts[name]` and calls `UI:setVariable`.

Known issue: when `UI:getVariable(name)` is falsy — which is the normal case for a variable
registered on the app store rather than on the page — the fallback `require("contoller.
Application")` has a typo and raises `module 'contoller.Application' not found`
(kwik5-plugin#44).

{{<img src="img/edit_variable-props.png" width="600">}}

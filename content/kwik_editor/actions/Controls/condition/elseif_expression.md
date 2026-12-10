---
title: Else If (expression)
weight: 60
summary: "Else If (expression) is [Else If](elseif.md) with a Lua expression instead of the comparison fields."
---

Else If (expression)

is [Else If](elseif.md) with a Lua expression instead of the comparison fields.

Parameters are:

* **expression** — the Lua expression, substituted as `elseif {{expression}} then`.

How it runs: `pageX/actionX.lua` emits the single line; the catalogue key is
`condition._elseif_` and it declares only `expression`. Like the other condition fragments
it needs the closing [End If](end_if.md) in the same action list.

{{<img src="img/elseif_expression-props.png" width="600">}}

---
title: If (expression)
weight: 40
summary: "If (expression) is the second form of the *If* command: instead of comparing two values it evaluates a Lua expression, which is how you test something the comparison fields cann…"
---

If (expression)

is the second form of the *If* command: instead of comparing two values it evaluates a Lua
expression, which is how you test something the comparison fields cannot express.

Parameters are:

* **expression** — a Lua expression, substituted as `if {{expression}} then`.

How it runs: the renderer emits `if {{expression}} then` (`pageX/actionX.lua`) and the block
is closed by [End If](end_if.md) — a condition is a *fragment*, not a module on its own, so the
action list has to contain the whole `if … end`.

The catalogue entry is `condition.__if_`; the trailing underscore is the expression form,
`__if` being [If](if.md) with the comparison fields.

{{<img src="img/if_expression-props.png" width="600">}}

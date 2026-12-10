---
title: While
weight: 10
summary: "While opens a loop that keeps running as long as its condition is true."
---

While

opens a loop that keeps running as long as its condition is true.

Parameters are:

* **condition** — the Lua condition, substituted as `while {{condition}} do`.

How it runs: `pageX/actionX.lua` emits `while {{condition}} do`; the loop is closed by
[End If](../condition/end_if.md) (`condition._end`), because the catalogue gives `loop` no
`_end` of its own. Loop commands are fragments: an action list has to carry the opening line
*and* the closing `end`, otherwise the generated module does not compile.

{{<img src="img/while-props.png" width="600">}}

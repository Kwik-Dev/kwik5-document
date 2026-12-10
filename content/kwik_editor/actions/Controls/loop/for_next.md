---
title: For in next
weight: 20
summary: "For in next iterates a table with Lua's `next`, i.e."
---

For in next

iterates a table with Lua's `next`, i.e. unordered, which is what you want when the order
does not matter.

Parameters are:

* **i_exp** — the key variable;
* **v_exp** — the value variable;
* **t_exp** — the table expression.

How it runs: `pageX/actionX.lua` emits `for {{i_exp}}, {{v_exp}} in next, {{t_exp}} do`; the
loop body runs until the table is exhausted. The catalogue used to declare a
single `condition` for this command; it now declares the three expressions the renderer
actually substitutes. Close the loop with [End If](../condition/end_if.md).

{{<img src="img/for_next-props.png" width="600">}}

---
title: For in pairs
weight: 30
summary: "For in pairs iterates a table with `pairs`, the same unordered walk as [For in next](for_next.md) through Lua's `pairs` function."
---

For in pairs

iterates a table with `pairs`, the same unordered walk as [For in next](for_next.md) through
Lua's `pairs` function.

Parameters are:

* **k_exp** — the key variable;
* **v_exp** — the value variable;
* **t_exp** — the table expression.

How it runs: `pageX/actionX.lua` emits `for {{k_exp}}, {{v_exp}} in pairs( {{t_exp}} ) do`. Close it with
[End If](../condition/end_if.md).

{{<img src="img/for_pairs-props.png" width="600">}}

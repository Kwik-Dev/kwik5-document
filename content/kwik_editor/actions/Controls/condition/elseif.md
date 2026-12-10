---
title: Else If
weight: 50
summary: "Else If tests another comparison when the preceding [If](if.md) was false, before falling through to [Else](else.md)."
---

Else If

tests another comparison when the preceding [If](if.md) was false, before falling through to
[Else](else.md).

Parameters are:

* **A1_**, **A2_Operand**, **A3_** — the left side of the comparison;
* **AB_Condition** — how the two comparisons join (`and`/`or`);
* **B1_**, **B2_Operand**, **B3_** — the right side.

How it runs: the renderer emits (`pageX/actionX.lua`, branch `condition._elseif`) `elseif {{A1_}} {{A2_Operand}} {{A3_}} {{AB_Condition}}
{{B1_}} {{B2_Operand}} {{B3_}} then`, one long line on purpose: the fields are optional and
an unused one renders empty. The catalogue declares exactly these seven keys, so this is
one command where template and model agree completely.

{{<img src="img/elseif-props.png" width="600">}}

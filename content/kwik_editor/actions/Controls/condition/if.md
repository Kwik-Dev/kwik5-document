---
title: If
weight: 10
summary: "If opens a conditional block: the commands between it and [End If](end_if.md) run only when the comparison holds."
---

If

opens a conditional block: the commands between it and [End If](end_if.md) run only when the
comparison holds.

Parameters are:

* **A1_**, **A2_Operand**, **A3_** — the left side of the comparison;
* **AB_Condition** — how the two comparisons join (`and` / `or`);
* **B1_**, **B2_Operand**, **B3_** — the right side.

How it runs: the renderer emits one line (`pageX/actionX.lua`, branch `condition.__if`),
`if {{A1_}} {{A2_Operand}} {{A3_}} {{AB_Condition}} {{B1_}} {{B2_Operand}} {{B3_}} then`;
unused fields simply render empty. `condition` commands are *fragments*: the action list has
to carry [End If](end_if.md) too, or the generated module does not compile.

The expression form of this command is [If (expression)](if_expression.md).

{{<img src="img/if-props.png" width="600">}}

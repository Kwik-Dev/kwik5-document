---
title: もし
weight: 10
summary: "条件ブロックを開始した場合、そのブロックと [End If](end_if.md) の間にあるコマンドは、比較条件が成立したときのみ実行されます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 59cba4a1a53ef6d9
translated_at: "2026-12-16"
---

もし

条件分岐ブロックを開始します。このブロックと [End If](end_if.md) の間にあるコマンドは、比較条件が成立したときのみ実行されます。

パラメーターは以下の通りです：

* **A1_**, **A2_Operand**, **A3_** — 比較演算の左辺です。
* **AB_Condition** — 2つの比較条件の結合方法 (`and` / `or`)
* **B1_**, **B2_Operand**, **B3_** — 右側。

動作の仕組み：レンダラーは1行（`pageX/actionX.lua`、ブランチ `condition.__if`）を出力します。`if {{A1_}} {{A2_Operand}} {{A3_}} {{AB_Condition}} {{B1_}} {{B2_Operand}} {{B3_}} then`。使用されていないフィールドは空の状態でレンダリングされます。`condition` コマンドは「フラグメント」です。生成されたモジュールをコンパイル可能にするには、アクションリストに [End If](end_if.md) を含める必要があります。

このコマンドの構文は [If (expression)](if_expression.md) です。

{{<img src="img/if-props.png" width="600">}}

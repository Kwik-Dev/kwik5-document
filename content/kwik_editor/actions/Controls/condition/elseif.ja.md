---
title: Else If
weight: 50
summary: "Else If は、直前の [If](if.md) が false だった場合に別の比較を行い、それでも条件を満たさない場合に [Else](else.md) へ処理を移します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: b471a144b6130e1f
translated_at: "2026-12-16"
---

Else If

直前の [If](if.md) が false であった場合に、[Else](else.md) へ移行する前に別の比較を行います。

パラメーターは以下の通りです：

* **A1_**, **A2_Operand**, **A3_** — 比較演算の左辺です。
* **AB_Condition** — 2つの比較条件の結合方法 (`and`/`or`)
* **B1_**, **B2_Operand**, **B3_** — 右側。

動作の仕組み：レンダラーは (`pageX/actionX.lua`, branch `condition._elseif`) `elseif {{A1_}} {{A2_Operand}} {{A3_}} {{AB_Condition}} {{B1_}} {{B2_Operand}} {{B3_}} then` を出力します。これは意図的に長い一行の形式になっています。各フィールドはオプションであり、使用されていないフィールドがある場合は空としてレンダリングされます。カタログにはこれら7つのキーが正確に定義されているため、テンプレートとモデルが完全に一致している状態のコマンドとなります。

{{<img src="img/elseif-props.png" width="600">}}

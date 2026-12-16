---
title: もし (expression) ならば
weight: 40
summary: "If (expression) は、*If* コマンドの第2の形式です。2つの値を比較する代わりに Lua 式を評価します。これにより、比較フィールドでは不可能な条件テストを行うことができます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 63fcb0500a33f64a
translated_at: "2026-12-16"
---

もし (expression) ならば

*If* コマンドの第2の形式では、2つの値を比較する代わりに Lua 式を評価します。これにより、比較フィールドでは表現できない条件のテストが可能になります。

パラメーターは以下の通りです：

* **expression** — `if {{expression}} then`として置換されるLua式。

動作の仕組み：レンダラーが `if {{expression}} then` (`pageX/actionX.lua`) を出力し、ブロックは [End If](end_if.md) によって閉じられます。条件は「フラグメント」であり、それ単体ではモジュールではないため、アクションリストには `if … end` 全体を含める必要があります。

カタログのエントリは `condition.__if_` です。末尾のアンダースコアは式を表しており、`__if` は比較フィールドを持つ [If](if.md) を意味します。

{{<img src="img/if_expression-props.png" width="600">}}

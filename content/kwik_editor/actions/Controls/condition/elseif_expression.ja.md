---
title: Else If ({expression})
weight: 60
summary: "Else If (expression) は、比較フィールドの代わりに Lua 式を使用する [Else If](elseif.md) です。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: b1564d5279880956
translated_at: "2026-12-16"
---

Else If ({expression})

比較フィールドの代わりにLua式を使用した[Else If](elseif.md)です。

パラメーターは以下の通りです：

* **expression** — `elseif {{expression}} then`として置換されるLua式

動作の仕組み：`pageX/actionX.lua` が単一行を出力します。カタログキーは `condition._elseif_` で、`expression` のみを宣言します。他の条件フラグメントと同様に、同じアクションリスト内に終了を示す [End If](end_if.md) が必要です。

{{<img src="img/elseif_expression-props.png" width="600">}}

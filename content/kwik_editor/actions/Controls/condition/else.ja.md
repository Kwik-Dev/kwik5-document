---
title: Else
weight: 20
summary: "Elseは、直前の[If](if.md)がfalseであり、かつどの[Else If](elseif.md)にも一致しなかった場合に、そのコマンドを実行します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 45856044a5841be3
translated_at: "2026-12-16"
---

Else

直前の [If](if.md) が false で、かつどの [Else If](elseif.md) にも一致しなかった場合に、そのコマンドを実行します。

パラメーターは以下の通りです：

* カタログには `condition._else` 用のキーが定義されていません。そのため、レンダラーは `else` のみをそのまま出力します。

動作の仕組み：`pageX/actionX.lua`は単一のキーワードを記述します。これはフラグメント（断片）であり、[If](if.md)と[End If](end_if.md)の間に記述する必要があります。単体では有効なLuaコードにはなりません。

{{<img src="img/else-props.png" width="600">}}

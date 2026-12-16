---
title: While
weight: 10
summary: "条件が真である限り、ループを実行し続けます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 76ca2c34d6942d29
translated_at: "2026-12-16"
---

While

条件が真である限り、ループを実行し続けます。

パラメーターは以下の通りです：

* **condition** — Luaの条件式。`while {{condition}} do`として置換されます。

動作の仕組み：`pageX/actionX.lua`は`while {{condition}} do`を出力します。カタログ自体には`loop`の`_end`が存在しないため、[End If](../condition/end_if.md) (`condition._end`) によってループが閉じられます。ループコマンドは断片です。アクションリストには開始行と終了の`end`の両方を含める必要があります。そうしないと、生成されたモジュールがコンパイルできません。

{{<img src="img/while-props.png" width="600">}}

---
title: 終了
weight: 30
summary: "End If は条件ブロックを閉じます。すべての [If](if.md)、[Else If](elseif.md)、[Else](else.md) には End If が必要です。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 722e5951e70f247a
translated_at: "2026-12-16"
---

終了

条件ブロックを閉じます — すべての [If](if.md)、[Else If](elseif.md)、[Else](else.md) にこれが必要です。

パラメーターは以下の通りです：

* none. `condition._end`にはキーが宣言されていないため、レンダラーは空の`end`を出力します。

動作の仕組み：`pageX/actionX.lua`が`end`を書き込みます。また、カタログ自体には`loop`の`_end`が存在しないため、`loop`のフラグメントも閉じられます。— [While](../loop/while.md)、[For in next](../loop/for_next.md)、[For in pairs](../loop/for_pairs.md) はこのコマンドによって閉じられます。

{{<img src="img/end_if-props.png" width="600">}}

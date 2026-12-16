---
title: 次へ
weight: 20
summary: "次回のイテレーションでは、Luaの `next` を使用したテーブルが以下のように展開されます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5b76519514f32252
translated_at: "2026-12-16"
---

次へ

Luaの `next` を使用してテーブルを反復処理します。これは順序が保証されないため、順序を問わない場合に最適です。

パラメーターは以下の通りです：

* **i_exp** — 主要な変数です。
* **v_exp** — 値の変数;
* **t_exp** — テーブル式。

動作の仕組み：`pageX/actionX.lua`が`for {{i_exp}}, {{v_exp}} in next, {{t_exp}} do`を出力します。テーブルの内容がなくなるまでループ本体が実行されます。このコマンドで単一の`condition`を宣言するために使用されていたカタログは、現在、レンダラーが実際に置換する3つの式を宣言するようになっています。ループは[End If](../condition/end_if.md)で閉じます。

{{<img src="img/for_next-props.png" width="600">}}

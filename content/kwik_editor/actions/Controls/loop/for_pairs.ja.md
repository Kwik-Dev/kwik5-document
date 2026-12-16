---
title: ペアで利用する場合
weight: 30
summary: "`pairs` を使用したペアによるテーブルの反復処理は、Lua の `pairs` 関数における [For in next](for_next.md) と同様に、順不同のウォークを行います。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 3b5a73555b5affd5
translated_at: "2026-12-16"
---

ペアで利用する場合

`pairs` を使用してテーブルを反復処理します。これは Lua の `pairs` 関数における [For in next](for_next.md) と同様の、順序付けられていない走査方法です。

パラメーターは以下の通りです：

* **k_exp** — 主要な変数です。
* **v_exp** — 値の変数;
* **t_exp** — テーブル式。

動作の仕組み：`pageX/actionX.lua`が`for {{k_exp}}, {{v_exp}} in pairs( {{t_exp}} ) do`を出力します。[End If](../condition/end_if.md)で終了します。

{{<img src="img/for_pairs-props.png" width="600">}}

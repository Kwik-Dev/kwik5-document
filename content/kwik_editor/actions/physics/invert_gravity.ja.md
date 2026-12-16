---
title: 重力を反転
weight: 30
summary: "Invert Gravityを使用すると、シーン全体の重力を反転または設定できます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 92c3aace924d81a7
translated_at: "2026-12-16"
---

重力を反転

シーン全体の重力を反転、または設定します。

パラメーターは以下の通りです：

* **x gravity**、**y gravity** (カタログキー `xg`、`yg`、どちらも `0`)。

動作の仕組み：`AC.Physics:gravity({{xg}}, {{yg}})`、および `physicsAction.lua` `M:gravity(gx, gy)` が `physics.setGravity(gx, gy)` を呼び出します。テンプレートとメソッドの両方が2つの数値を直接受け取っている点に注意してください。宣言された `_target` は使用されないため、このアクションに対して選択するレイヤーはありません。

{{<img src="img/invert_gravity-props.png" width="600">}}

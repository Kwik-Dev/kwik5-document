---
title: 力を適用
weight: 10
summary: "Apply Forceは、タップや爆発、ジャンプなどの動作に合わせて、物理ボディに一度限りのインパルス（衝撃）を加えます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: bef152b0d8078f3c
translated_at: "2026-12-16"
---

力を適用

タップ、爆発、ジャンプなどの動作に合わせて、物理ボディに一度限りのインパルス（衝撃）を与えます。

パラメーターは以下の通りです：

* **target** — 力が加わる対象のレイヤー (`_target`, `""`)
* **x force**、**y force** — 各軸にかかる力（インパルス）

実行プロセス：`obj = UI.sceneGroup["{{target}}"]`の後に`AC.Physics:applyForce(obj, {{xForce}}, {{yForce}})`を実行します。次に`physicsAction.lua`が`M:applyForce(obj, xForce, yForce)`を呼び出し、`obj:applyForce(xForce, yForce, obj.x, obj.y)`を実行します。

`obj` は実際に物理ボディを保持しているディスプレイオブジェクトである必要があります。そのため、まずページで物理演算を開始し、そのレイヤーの body クラスをアタッチしてください。そうしないと、オブジェクトにそのメソッドが存在しないためです。

{{<img src="img/apply_force-props.png" width="600">}}

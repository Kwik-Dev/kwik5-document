---
title: 再生フィルター
weight: 10
summary: "Play Filterは、レイヤーに適用されたカラーやフィルター効果のレイヤーアニメーションを開始します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: b62b03e83bef03d7
translated_at: "2026-12-16"
---

再生フィルター

フィルターレイヤー（レイヤーに適用される色やフィルター効果）のアニメーションを開始します。

パラメーターは以下の通りです：

* **target** — フィルターレイヤー (`_target`, `""`)

動作の流れ：`obj = UI.sceneGroup["{{target}}"]`の後に`AC.Filter:play(obj)`を実行します。`filterAction.lua`が`M:play(obj)`を実行すると、そのレイヤーにアタッチされているフィルタークラス（`obj.proxy`）のトランジションが再生されます。

{{<img src="img/play-props.png" width="600">}}

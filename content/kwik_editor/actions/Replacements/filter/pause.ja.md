---
title: 一時停止フィルター
weight: 20
summary: "Pause Filterを使用すると、フィルターを削除することなく、フィルターアニメーションを一時停止できます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: c7b7b1931d07e78b
translated_at: "2026-12-16"
---

一時停止フィルター

フィルターアニメーションを削除せずに一時停止します。

パラメーターは以下の通りです：

* **target** — フィルターレイヤー (`_target`, `""`)

動作の流れ：`obj = UI.sceneGroup["{{target}}"]` の後に `AC.Filter:pause(obj)` が実行されます。`filterAction.lua` `M:pause(obj)` はフィルターのトランジションを一時停止します。

{{<img src="img/pause-props.png" width="600">}}

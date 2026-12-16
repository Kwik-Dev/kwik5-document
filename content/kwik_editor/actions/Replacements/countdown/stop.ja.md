---
title: カウントダウンを停止
weight: 30
summary: "Stop Countdownは、実行中のカウントダウンをその時点の状態のまま停止します。[Reset](reset.md)とは動作が異なります。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: a060d32f3e83a52e
translated_at: "2026-12-16"
---

カウントダウンを停止

[Reset](reset.md)とは異なり、実行中のカウントダウンをその時点の状態で停止します。

パラメーターは以下の通りです：

* **target** — カウンターの名前 (`_target`, `""`)

動作の流れ：`obj = UI.timers["{{target}}__counter"]` の後に `AC.Countdown:stop(obj)` が実行されます。`countdownAction.lua` `M:stop(obj)` はそのタイマーをキャンセルします。

{{<img src="img/stop-props.png" width="600">}}

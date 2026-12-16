---
title: タイマーをキャンセル
weight: 40
summary: "Cancel Timerはタイマーを停止して削除します。[Pause Timer](pause.md)とは異なり、停止した後に再開することはできません。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 79a9af2979a3a065
translated_at: "2026-12-16"
---

タイマーをキャンセル

タイマーを停止して削除します。 [Pause Timer](pause.md) とは異なり、停止した後に再開することはできません。

パラメーターは以下の通りです：

* **target** — タイマーの名前 (`_target`, `""`)

実行プロセス：`obj = UI.timers["{{target}}"]`の次に`AC.Timer:cancel(obj)`を実行します。`timerAction.lua`が`M:cancel(obj)`を呼び出し、`timer.cancel(obj)`を実行します。

{{<img src="img/cancel-props.png" width="600">}}

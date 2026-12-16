---
title: タイマーの再開
weight: 30
summary: "Resume Timerは、[Pause Timer](pause.md)で一時停止されたタイマーを再開します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 45dfa2dd360863dc
translated_at: "2026-12-16"
---

タイマーの再開

[Pause Timer](pause.md) で一時停止したタイマーを再開します。

パラメーターは以下の通りです：

* **target** — タイマーの名前 (`_target`, `""`)

実行プロセス：`obj = UI.timers["{{target}}"]`の次に`AC.Timer:resume(obj)`を実行します。`timerAction.lua`が`M:resume(obj)`を呼び出し、さらに`timer.resume(obj)`を呼び出します。

{{<img src="img/resume-props.png" width="600">}}

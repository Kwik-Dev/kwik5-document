---
title: タイマーの一時停止
weight: 20
summary: "Pause Timerは、実行中のタイマーを破棄せずに一時停止します。そのため、[Resume Timer](resume.md)を使ってタイマーを再開させることが可能です。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 06d6a77b9f9e7bc1
translated_at: "2026-12-16"
---

タイマーの一時停止

実行中のタイマーを破棄せずに一時停止します。これにより、[Resume Timer](resume.md) でタイマーの再開が可能になります。

パラメーターは以下の通りです：

* **target** — [Create Timer](create.md) で指定したタイマーの**名前** (`_target`, `""`) です。

動作の流れ：`obj = UI.timers["{{target}}"]`の後に`AC.Timer:pause(obj)`が実行されます。`timerAction.lua`が`M:pause(obj)`を呼び出し、`timer.pause(obj)`を実行します。もしページ内でそのタイマーが作成されなかった場合、`obj`はnilとなり、`timer.pause(): invalid timerId or tag`というエラーとともにアクションが失敗します。

{{<img src="img/pause-props.png" width="600">}}

---
title: 履歴書フィルター
weight: 30
summary: "Resume Filterは、一時停止されたフィルターアニメーションを再開します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: c7c9d82a2e853b0f
translated_at: "2026-12-16"
---

履歴書フィルター

一時停止したフィルターアニメーションを再開します。

パラメーターは以下の通りです：

* **target** — フィルターレイヤー (`_target`, `""`)

動作の流れ：`obj = UI.sceneGroup["{{target}}"]`の後に`AC.Filter:resume(obj)`が実行され、`filterAction.lua` `M:resume(obj)`によってトランジションが再開されます。（以前のビルドでは、このブランチから`AC.Audio:resume`をレンダリングしていましたが、現在のテンプレートではフィルタークラスを呼び出しています。）

{{<img src="img/resume-props.png" width="600">}}

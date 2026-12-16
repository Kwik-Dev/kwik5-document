---
title: 動画を一時停止
weight: 20
summary: "Pause Videoは、再生中のビデオを一時停止し、その再生位置を保持します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: c6ec0db52c9e9741
translated_at: "2026-12-16"
---

動画を一時停止

再生中のビデオを一時停止し、その位置を保持します。

パラメーターは以下の通りです：

* **target** — ビデオ (`_target`, `""`)

動作の流れ：`obj = UI.videos["{{target}}"]`の後に`AC.Video:pause(obj)`を実行します。`videoAction.lua`または`M:pause(obj)`を押すと再生が一時停止します。

{{<img src="img/pause-props.png" width="600">}}

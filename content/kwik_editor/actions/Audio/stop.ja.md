---
title: オーディオを停止
weight: 50
summary: "Stop Audioはオーディオを停止して巻き戻しを行うため、[Pause Audio](pause.md)とは異なり、次に再生を開始する際は最初から再生されます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 69f553587d1a2471
translated_at: "2026-12-16"
---

オーディオを停止

オーディオを停止して巻き戻すため、[Pause Audio](pause.md) とは異なり、次に再生を開始したときは最初から再生されます。

パラメーターは以下の通りです：

* **target** — オーディオ (`_target`, `""`)

動作の流れ：`obj = UI.audios["{{target}}"]`、次に`AC.Audio:stop(obj)`が実行されます。`audioAction.lua` `M:stop(target)`が停止し、そのチャンネルを解放します。

{{<img src="img/stop-props.png" width="600">}}

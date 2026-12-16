---
title: オーディオの再生を再開
weight: 30
summary: "[Pause Audio](pause.md) で一時停止した位置から、オーディオの再生を再開します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 2620a6037e4cafda
translated_at: "2026-12-16"
---

オーディオの再生を再開

[Pause Audio](pause.md) で一時停止した位置から、オーディオの再生を再開します。

パラメーターは以下の通りです：

* **target** — オーディオ (`_target`, `""`)

動作の流れ：`obj = UI.audios["{{target}}"]` の後に `AC.Audio:resume(obj)` が実行され、`audioAction.lua` によって `M:resume(target)` がチャンネルを再開します。（以前のバージョンでは `pageX/actionX.lua` はここでの `AC.Audio:rewind` と呼ばれており、再開ではなくオーディオを最初から再生していましたが、現在はテンプレートとクラスが一致しています。）

{{<img src="img/resume-props.png" width="600">}}

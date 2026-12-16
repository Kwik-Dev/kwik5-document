---
title: 動画の巻き戻し
weight: 30
summary: "Rewind Videoは、ビデオを最初のフレームまで巻き戻します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: a115311e9c8a95b2
translated_at: "2026-12-16"
---

動画の巻き戻し

動画を最初のフレームに戻します。

パラメーターは以下の通りです：

* **target** — ビデオ (`_target`, `""`)

動作の流れ：`obj = UI.videos["{{target}}"]`の後に`AC.Video:rewind(obj)`を実行します。`videoAction.lua`と`M:rewind(obj)`を使用すると、再生を最初からやり直すことなく巻き戻すことができます。

{{<img src="img/rewind-props.png" width="600">}}

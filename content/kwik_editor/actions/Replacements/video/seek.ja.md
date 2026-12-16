---
title: Seek Video
weight: 60
summary: "Seek Videoは、動画を再生してその位置まで進めるのではなく、指定した位置までジャンプします。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 963254c06da7b4cf
translated_at: "2026-12-16"
---

Seek Video

動画を再生してその位置まで進めるのではなく、指定した位置までスキップします。

パラメーターは以下の通りです：

* **target** — ビデオ (`_target`, `""`);
* **seconds** — ジャンプ先の秒数

動作の流れ：`obj = UI.videos["{{target}}"]`、次に`AC.Video:seek(obj, {{seconds}})`の順で実行されます。実装は`videoAction.lua` `M:seek(obj, seconds)`です。

{{<img src="img/seek-props.png" width="600">}}

---
title: オーディオのフェードアウト
weight: 130
summary: "Fade Out Audioは、指定した秒数でオーディオを徐々に無音にし、停止させます。[Fade Audio](fade.md)の対となる機能です。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: b18a1d5cfc70e215
translated_at: "2026-12-16"
---

オーディオのフェードアウト

指定した秒数でオーディオをフェードアウトさせて無音にし、再生を停止します。[Fade Audio](fade.md)の対になる機能です。

パラメーターは以下の通りです：

* **target** — フェードアウトさせるオーディオ（カタログ内の `_target` または `""`）
* **duration** — `""` フェードの継続時間。

実行プロセス：`obj = UI.audios["{{target}}"]`の後に`AC.Audio:fadeOut(obj, {{duration}})`を実行します。次に`audioAction.lua`が`M:fadeOut(target, duration)`を呼び出し、`audio.fadeOut{channel = target.audioChannel, time = duration}`を実行します。

[Fade Audio](fade.md)と同様に、カタログのタイプが文字列として`duration`されていますが、実行時には数値が求められます。

{{<img src="img/fade_out-props.png" width="600">}}

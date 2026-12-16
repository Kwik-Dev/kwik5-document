---
title: オーディオを一時停止
weight: 20
summary: "Pause Audioは再生中のオーディオを一時停止し、[Resume Audio](resume.md)で再開できるようにその位置を保持します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 0e8ed2592ec4b605
translated_at: "2026-12-16"
---

オーディオを一時停止

再生中のオーディオを一時停止し、その位置を保持します。[Resume Audio](resume.md) で再開できます。

パラメーターは以下の通りです：

* **target** — オーディオ (`_target`, `""`)

動作の流れ：`obj = UI.audios["{{target}}"]`、次に`AC.Audio:pause(obj)`を実行します。`audioAction.lua` `M:pause(target)`によって、そのチャンネルが一時停止されます。

ページの `audios` テーブルにその名前のエントリが存在しない場合、`obj` は nil となり、呼び出しに失敗します。オーディオはモデル内だけでなく、ページ上でも宣言されている必要があります。

{{<img src="img/pause-props.png" width="600">}}

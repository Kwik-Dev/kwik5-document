---
title: オーディオを再生
weight: 10
summary: "Play Audioは、チャンネル、ディレイ、ループ回数、フェードインの設定を一度の呼び出しでまとめて実行し、シーン内でオーディオを再生します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5b296f347de82de3
translated_at: "2026-12-16"
---

オーディオを再生

チャンネル、ディレイ、ループ回数、フェードインを一つのコールでまとめて、シーン内のオーディオ再生を開始します。

パラメーターは以下の通りです：

* **target** — ページの `audios` テーブルに登録されているオーディオ (`_target`, `""`)
* **channel** — `""`. 再生に使用するチャンネル。チャンネルを切り替えることで、2つのオーディオを入れ替えることができます。
* **delay** — `""`. 再生が開始されるまでの秒数
* **loops** — `""`. 繰り返し回数を指定します（`0` = 1回再生）。
* **fade in** — `""`. フェードインの長さ（ミリ秒単位）
* **volume** — `""`. 再生音量
* **listener** — `""`. オーディオの再生終了時に通知するリスナーの名前です。

動作の流れ：`obj = UI.audios["{{target}}"]`、次に`AC.Audio:play(UI, obj, {{channel}}, {{delay}}, {{loops}}, {{fadein}}, {{volume}}, "{{listener}}")`が実行されます。その後、`audioAction.lua`と`M:play(UI, target, _channel, _delay, _loops, _fadein, _volume, _listener)`がそれらを`audio.play`へ転送します。

カタログのタイプ `channel`、`delay`、`loops`、`fadein`、`volume` は空の文字列として扱われていますが、ランタイムは数値を必要とします。数値をアクションモデルに保存するか、呼び出し時に文字列を受け取るようにしてください。`listener` はテンプレートによって引用符で囲まれており、ここでの唯一の純粋なテキスト引数です。

{{<img src="img/play-props.png" width="600">}}

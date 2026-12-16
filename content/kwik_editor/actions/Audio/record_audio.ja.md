---
title: オーディオを録音
weight: 110
summary: "Record Audioは、マイクからの音声をファイルに記録し、書き込みが完了次第すぐに再生を開始できます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 0fec4615c5c1979a
translated_at: "2026-12-16"
---

オーディオを録音

マイクからの音声をファイルに記録し、書き込みが完了次第すぐに再生を開始できます。

パラメーターは以下の通りです：

* **filename** — `""`. 書き込むファイル;
* **duration** — `0`. ミリ秒単位の録音時間
* **alpha** — `1`. レコーディングインジケーターの不透明度
* **自動再生** — `false`. レコーディング終了時に再生を開始します。
* **volume** — `1`. 再生音量
* **listener** — `""`. レコーディング終了時に通知されます。

動作の流れ：`obj = UI.audios["{{target}}"]`、次に`AC.Audio:record(UI, {{duration}}, "{{filename}}", {{alpha}}, {{autoPlay}}, {{volume}}, "{{listener}}")`。`audioAction.lua` `M:record(UI, duration, filename, alpha, autoPlay)`。

カタログとテンプレートの間に、注意すべき2つの乖離があります。まず、カタログではこのコマンドに対して**no** `target` と宣言されているにもかかわらず、テンプレートは依然として `UI.audios["{{target}}"]` を参照しています。次に、実装側は5つの引数を取るのに対し、テンプレートは6つの引数を渡しており、その結果 `volume` と `listener` が実装まで届いていません。

{{<img src="img/record_audio-props.png" width="600">}}

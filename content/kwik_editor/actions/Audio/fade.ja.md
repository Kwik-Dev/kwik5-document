---
title: オーディオのフェード
weight: 120
summary: "Fade Audioは、音声を急に切るのではなく、指定した秒数でターゲットの音量まで変化させます。ページ遷移中のBGMなどに最適な機能です。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: e9b965fdcb177fe8
translated_at: "2026-12-16"
---

オーディオのフェード

オーディオの音量を急激に変化させるのではなく、指定した秒数でターゲットの値まで緩やかに変化させます。ページ遷移時のBGMなどに最適な処理です。

パラメーターは以下の通りです：

* **target** — カタログ（`""`）内で`_target`によって宣言された、フェードアウトさせるオーディオ
* **duration** — `""`. ランプの持続時間
* **volume** — `""`. ランプアップ先の音量。

動作の流れ：`obj = UI.audios["{{target}}"]`、次に`AC.Audio:fade(obj, {{duration}}, {{volume}})` (`pageX/actionX.lua`) が実行され、`audioAction.lua`と`M:fade(target, duration, volume)`が`audio.fade{channel = target.audioChannel, time = duration, volume = volume}`に渡されます。

テンプレートとカタログの間で**型**の不一致が発生しています。カタログでは `duration` と `volume` を空の文字列として宣言していますが、実装ではこれらを `time` および `volume` 型の数値として `audio.fade` に渡しています。数値をアクションモデル（`models/<page>/commands/fade.json`）に保存しないと、呼び出し時に文字列が渡されてしまいます。

{{<img src="img/fade-props.png" width="600">}}

---
title: 動画を再生
weight: 10
summary: "Play Videoはビデオレイヤーを開始します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 87ef63434eb218c5
translated_at: "2026-12-16"
---

動画を再生

ビデオレイヤーを開始します。

パラメーターは以下の通りです：

* **target** — `UI.videos`で参照されたビデオ（`_target`, `""`）

動作の流れ：`obj = UI.videos["{{target}}"]`の次に`AC.Video:play(obj)`を実行します。`videoAction.lua`を実行すると`M:play(obj)`が再生を開始します。また、このクラスには`resume`がないため、[Resume](resume.md)の最終的な呼び出し先もこれになります。

{{<img src="img/play-props.png" width="600">}}

---
title: ミュートのオン/オフ
weight: 70
summary: "ミュートのオン/オフは、単一のオーディオではなく、アプリ全体のミュート状態を切り替えます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 43ed6f4d08d0f70d
translated_at: "2026-12-16"
---

ミュートのオン/オフ

単一のオーディオではなく、アプリ全体のミュート状態を切り替えます。

パラメーターは以下の通りです：

* カタログには `audio.muteUnmute` 用のキーが定義されていないため、レンダラーは何も代用しません。引数なしの `AC.Audio:muteUnmute()` を出力します。

動作の仕組み：`audioAction.lua` `M:muteUnmute()` はアプリの `audio.setMuted` を切り替えるためのものです。そのため、パネルには入力項目がありません。

{{<img src="img/mute_unmute-props.png" width="600">}}

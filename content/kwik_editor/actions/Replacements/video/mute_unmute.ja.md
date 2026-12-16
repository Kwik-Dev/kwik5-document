---
title: 動画のミュート / ミュート解除
weight: 50
summary: "ビデオのミュート / ミュート解除は、再生中のビデオの音声を切り替えます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 1cc9c0ba9f025d15
translated_at: "2026-12-16"
---

動画のミュート / ミュート解除

再生中のビデオの音声を反転させます。

パラメーターは以下の通りです：

* カタログには `video.muteUnmute` 用のキーが定義されていないため、レンダラーは何も置換せず、`AC.Video:muteUnmute(UI)` をそのまま出力します。

動作の仕組み：`videoAction.lua` `M:muteUnmute(UI)` は特定のビデオに対してではなく、ページ全体に対して作用します。そのため、パネル内に選択対象が表示されない仕組みになっています。

{{<img src="img/mute_unmute-props.png" width="600">}}

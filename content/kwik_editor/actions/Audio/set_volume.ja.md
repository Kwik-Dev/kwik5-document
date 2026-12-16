---
title: 音量を設定
weight: 60
summary: "Set Volumeは、他のミックスに影響を与えることなく、特定のオーディオの音量のみを変更します。これは[Set Master Volume](set_master_volume.md)の各チャンネル版の機能です。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: d923237a27e8fd0f
translated_at: "2026-12-16"
---

音量を設定

他のミックスには一切影響を与えず、特定のオーディオの音量のみを変更します。これは [Set Master Volume](set_master_volume.md) のチャンネルごとのカウンターパートです。

パラメーターは以下の通りです：

* **target** — オーディオ (`_target`, `""`);
* **volume** — `""`。新しいボリューム。

動作の流れ：`obj = UI.audios["{{target}}"]`、次に`AC.Audio:setVolume(obj, {{volume}})`を実行します。`audioAction.lua` `M:setVolume(target, volume)`でそのチャンネルの音量を設定します。

カタログが文字列として `volume` と型付けされていますが、ランタイムは数値を必要としています。

{{<img src="img/set_volume-props.png" width="600">}}

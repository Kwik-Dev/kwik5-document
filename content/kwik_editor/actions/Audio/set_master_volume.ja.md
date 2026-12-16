---
title: マスターボリュームを設定
weight: 140
summary: "Set Master Volumeは、単一のオーディオではなく、アプリ全体のマスターボリュームを設定します。これは、すべてのチャンネルがミックスされる際の基準となる値です。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 791a6edf9d33e780
translated_at: "2026-12-16"
---

マスターボリュームを設定

単一のオーディオではなく、アプリ全体のマスターボリュームを設定します。これは、すべてのチャンネルがミックスされる際の基準となる値です。

パラメーターは以下の通りです：

* **volume** — `""`。新しいマスターボリュームです。

動作の仕組み：`audioAction.lua` `M:setMasterVolume(volume)` が `audio.setVolume(volume)` を呼び出します。

パネルには表示されませんが、レンダラーは依然として `obj = UI.audios["{{target}}"]` (`pageX/actionX.lua`) で起動します。また、カタログにはこのコマンドに対する `target` が**存在しない**ため、ルックアップは常に空となり、オブジェクトは決して使用されません。オーディオはボリュームのみで設定されています。この行は、他のコマンドの残骸です。

{{<img src="img/set_master_volume-props.png" width="600">}}

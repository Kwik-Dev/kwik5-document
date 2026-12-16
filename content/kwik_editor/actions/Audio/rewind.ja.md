---
title: オーディオの巻き戻し
weight: 40
summary: "Rewind Audioは、オーディオの再生を停止することなく開始位置まで巻き戻します。オーディオの再生状態はそのまま保持されます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: daeedd949b9e6731
translated_at: "2026-12-16"
---

オーディオの巻き戻し

再生を停止することなくオーディオを最初に戻します。オーディオの再生状態はそのまま保持されます。

パラメーターは以下の通りです：

* **target** — オーディオ (`_target`, `""`)

動作の流れ：`obj = UI.audios["{{target}}"]`、次に`AC.Audio:rewind(obj)`を実行します。`audioAction.lua`を実行すると、`M:rewind(target)`によってそのチャンネルが巻き戻されます。

{{<img src="img/rewind-props.png" width="600">}}

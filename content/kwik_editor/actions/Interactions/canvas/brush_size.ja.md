---
title: ブラシサイズ
weight: 20
summary: "ブラシサイズは、キャンバスに描画する際のストロークの太さを設定します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 03ef8b416e95b67b
translated_at: "2026-12-16"
---

ブラシサイズ

キャンバスの描画に使用する線の太さを設定します。

パラメーターは以下の通りです：

* **size** — カタログ上では `NIL` と定義されています（これは `pairs()` によって隠されている未指定の値です）。レンダラーはこれを引用符なしで置換するため、アクションの実行時には数値である必要があります。

動作の流れ：`obj = UI.sceneGroup[UI.canvas]`、次に`AC.Canvas:brushSize(obj, {{size}})`を実行します。`canvasAction.lua` `M:brushSize(canvas, size)`はキャンバスの幅を保存します。

{{<img src="img/brush_size-props.png" width="600">}}

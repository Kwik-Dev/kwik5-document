---
title: キャンバスを消去
weight: 30
summary: "Erase Canvasを使用すると、キャンバス上に描画された内容を消去できます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 6b8f17af66537568
translated_at: "2026-12-16"
---

キャンバスを消去

キャンバス上の描画内容を消去します。

パラメーターは以下の通りです：

* カタログには `canvas.erase` 用のキーが定義されておらず、レンダラーは置換を行わずに `AC.Canvas:erase(obj)` を出力しています。

動作の仕組み：`canvasAction.lua` `M:erase(canvas)` はキャンバスをクリアします。`obj` が使用するラインは *brush* ブランチ（`obj = UI.sceneGroup[UI.canvas]`）によって割り当てられるため、このコマンドは断片的なものです。アクションリスト内で使用する場合は、`obj` を確立したコマンドの後に記述する必要があります。そうしないと、参照が nil になってしまいます。

{{<img src="img/erase_canvas-props.png" width="600">}}

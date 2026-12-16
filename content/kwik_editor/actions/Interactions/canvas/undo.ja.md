---
title: Undo
weight: 50
summary: "元に戻す（Undo）を実行すると、キャンバスから最後に行ったストロークが削除されます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 379b468d1e1cc259
translated_at: "2026-12-16"
---

Undo

キャンバス上の最後のストロークを取り消します。

パラメーターは以下の通りです：

* カタログにキーが定義されていないため、レンダラーは `AC.Canvas:undo(obj)` を出力します。

動作の仕組み：`canvasAction.lua` `M:undo(canvas)` はキャンバスの Undo スタックをクリアします。[Erase Canvas](erase_canvas.md) と同様に、`obj` の参照はブラシのブランチから取得されるため、その値を設定したコマンドの後に実行する必要があります。

{{<img src="img/undo-props.png" width="600">}}

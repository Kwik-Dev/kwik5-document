---
title: やり直し
weight: 60
summary: "Redoを実行すると、[Undo](undo.md)で取り消した直前のストロークが再度適用されます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: bf3fbd47348d6c19
translated_at: "2026-12-16"
---

やり直し

[Undo](undo.md) で取り消した直前のストロークを再度適用します。

パラメーターは以下の通りです：

* カタログにキーが定義されていないため、レンダラーは `AC.Canvas:redo(obj)` を出力します。

動作の仕組み：`canvasAction.lua` `M:redo(canvas)` は、未完了のスタックからストロークを戻します。他のキャンバスの断片と同様に、`obj` の参照はブラシのブランチから取得されます。

{{<img src="img/redo-props.png" width="600">}}

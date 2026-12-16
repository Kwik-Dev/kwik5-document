---
title: フィルターをキャンセル
weight: 40
summary: "Cancel Filterは、フィルターアニメーションをキャンセルしてエフェクトを削除します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: a4a868fe9d5ccf3b
translated_at: "2026-12-16"
---

フィルターをキャンセル

フィルターアニメーションをキャンセルし、エフェクトを削除します。

パラメーターは以下の通りです：

* **target** — フィルターレイヤー (`_target`, `""`)

動作の流れ：`obj = UI.sceneGroup["{{target}}"]`の後に`AC.Filter:cancel(obj)`が実行されます。`filterAction.lua`または`M:cancel(obj)`でトランジションをキャンセルできます。メソッド名は`cancel`です。以前のテンプレートでは`cancle`と表記されていたため、以前は`attempt to call method 'cancle'`というエラーが発生していました。

{{<img src="img/cancel-props.png" width="600">}}

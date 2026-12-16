---
title: トラッキング変数のリセット
weight: 20
summary: "Restart Tracking Var は、ページの変数のトラッキングを再開します。これにより、値が変更されたときにコマンドを実行する「after」の動作が、現在の状態から再度評価されます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 2dc3aa91b82255bd
translated_at: "2026-12-16"
---

トラッキング変数のリセット

ページの変数の追跡を再開します。これにより、値が変更されたときにコマンドを実行するといった「after」の動作が、現在の状態から改めて評価されます。

パラメーターは以下の通りです：

* none. `variable.restartTrackVars` にはキーが定義されていないため、レンダラーは何も置換せず、`AC.Var:restartTrackVars()` をそのまま出力します。

動作の仕組み：`variableAction.lua` `M:restartTrackVars(params)` はページ上の追跡されている値をリセットします。これにより、次の変更時に変数の *isAfter* コマンドが再び実行されるようになります。

{{<img src="img/restart_track_variable-props.png" width="600">}}

---
title: プレイアクション
weight: 70
summary: "Play Actionは、名前を指定して別のアクションコマンドを実行します。これにより、アクションを複製することなく、一連の連鎖的な動作を実行できます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 57e29c263bfb9378
translated_at: "2026-12-16"
---

プレイアクション

指定した名前の別のコマンドを実行します。これにより、アクションを複製することなく、一つのアクションから一連の動作（チェーン）を実行できます。

パラメーターは以下の通りです：

* **target** — 実行するアクション（カタログ内では `_target`、`""`）
* **params** — `""`. そのアクションに渡される引数です。

動作の仕組み： `AC.Action:play(UI, "{{target}}", "{{params}}")`; `actionAction.lua` `M:play(UI, name, params)` は、シーン内から指定されたコマンドを検索して実行します。

カタログとテンプレートの間でターゲットキーの不一致が発生しています。カタログでは `_target` と宣言されていますが、レンダラーは `{{target}}` (`pageX/actionX.lua`) に置換しています。そのため、モデルが `target` も保持していない限り、生成されたモジュールには名前が空の状態で含まれてしまいます。これは、複数のコマンドに影響を与えている `_target` と `{{target}}` の不一致と同じ問題です。

{{<img src="img/play_action-props.png" width="600">}}

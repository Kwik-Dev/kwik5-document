---
title: Play Action Sequential
weight: 100
summary: "Play Action Sequentialは、ページの各アクションコマンドを一度に実行するのではなく、あらかじめ決められた順序に従って一つずつ実行します。単一のトリガーによる実行ではなく、スクリプト化された一連のアクションとして動作します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: f7dbbd1222eb7df0
translated_at: "2026-12-16"
---

Play Action Sequential

ページの実行コマンドを一度に実行するのではなく、順番に一つずつ実行します。単一のトリガーではなく、スクリプト化された一連のアクションとして動作します。

パラメーターは以下の通りです：

* **filter** — `""`. このテキストを含む名前のアクションのみがキューに追加されます。
* **1回再生** — `true`. シーケンスを繰り返さず、1回だけ実行します。

動作の仕組み： `AC.Action:playSequential(UI, {{playOnce}}, "{{filter}}")`; `actionAction.lua` `M:playSequential(UI, playOnce, filter)` がシーンにコマンド（`UI.scene:getCommands()`）を要求し、再生済みのコマンドを `UI.playedActions` で追跡します。カタログとテンプレートの内容は一致します。

{{<img src="img/play_sequential-props.png" width="600">}}

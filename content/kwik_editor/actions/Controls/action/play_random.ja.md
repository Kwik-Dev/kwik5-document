---
title: ランダム再生
weight: 90
summary: "Play Randomは、フィルタリングされたリストの中からランダムに選ばれた1つのアクションコマンドを実行します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: a246e543cd09b120
translated_at: "2026-12-16"
---

ランダム再生

フィルタリングされたリストの中から、ランダムに選ばれた1つのアクションコマンドを実行します。

パラメーターは以下の通りです：

* **filter** — `""`. このテキストを含む名前のアクションのみが候補となります。
* **play once** — `true`. 選択したアクションを繰り返さず、1回だけ実行します。

動作の仕組み： `AC.Action:playRandom(UI, {{playOnce}}, "{{filter}}")`; `actionAction.lua` `M:playRandom(UI, playOnce, filter)` は、ページのコマンド（`UI.scene:getCommands()`）を収集してフィルタリングし、そのうちの1つを実行します。

{{<img src="img/play_random-props.png" width="600">}}

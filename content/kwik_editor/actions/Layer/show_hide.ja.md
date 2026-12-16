---
title: 表示/非表示
weight: 120
summary: "Show/Hideは、レイヤーの表示または非表示を切り替えます。オプションでフェード効果を適用したり、トグル動作として使用したりすることも可能です。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 48801f4ac697a39a
translated_at: "2026-12-16"
---

表示/非表示

レイヤーの表示・非表示を切り替えます。フェード効果の適用や、トグル動作への設定も可能です。

パラメーターは以下の通りです：

* **target** — レイヤー (`_target`, `""`);
* **hide** — `true`. `true`で非表示にし、`false`で表示します。
* **toggle** — `true`. 指定された方向を無視し、レイヤーの現在の状態を反転させます。
* **time** — `0`. フェードの長さ
* **delay** — `0`. 変更が行われるまでの待ち時間。

動作の流れ：`obj = UI.sceneGroup["{{target}}"]`の後に`AC.Layer:showHide(obj, {{hide}}, {{toggle}}, {{time}}, {{delay}})`を実行します。`layerAction.lua`が`M:showHide(obj, hide, toggle, time, delay)`をビルドしてスケジュールします。なお、テンプレートの引数の順序は`hide, toggle, time, delay`となっており、カタログのアルファベット順とは異なりますのでご注意ください。

{{<img src="img/show_hide-props.png" width="600">}}

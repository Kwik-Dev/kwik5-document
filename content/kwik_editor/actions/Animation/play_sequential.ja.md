---
title: シーケンシャル再生
weight: 50
summary: "Play Sequentialは、ページの各アニメーションを順番に再生します。アニメーション可能なオブジェクトのリストを順番に辿り、前のオブジェクトが終了すると同時に次のオブジェクトを開始するため、シーンに……"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: fff4e40c5c59205d
translated_at: "2026-12-16"
---

シーケンシャル再生

ページの各アニメーションを順番に再生します。アニメーション可能なオブジェクトのリストが順に処理され、前のオブジェクトが終了すると同時に次のオブジェクトが開始されるため、個別のタイマーを設定することなくシーンの演出（コレオグラフィ）を行うことができます。

パラメーターは以下の通りです：

* **filter** — `""`. このテキストを含む名前のアニメーションのみがキューに追加されます。空欄の場合は、ページ上のすべての形式のアニメーションが対象となります。
* **play once** — `true`. シーケンスをループさせず、1回だけ再生します。

動作の仕組み：レンダラーは両方の値を `AC.Animation:playSequential(UI, {{playOnce}}, "{{filter}}")` (`pageX/actionX.lua`) として直接置換します。その後、`animationAction.lua` `M:playSequential(UI, playOnce, filter)` が `UI.animations` から候補を収集し、`UI.playedAnimations` で実行済みの項目を追跡します。このコマンドについては、カタログとテンプレートの内容が一致しています。

{{<img src="img/play_sequential-props.png" width="600">}}

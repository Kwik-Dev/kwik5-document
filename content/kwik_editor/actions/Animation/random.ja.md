---
title: ランダム再生
weight: 40
summary: "Play Randomは、フィルタリングされたリストの中からアニメーションを1つ選んで再生します。これにより、シーンに入るたびに異なる演出を実現できます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 26bc6aa8a3ee6c9d
translated_at: "2026-12-16"
---

ランダム再生

フィルタリングされたリストからアニメーションを1つ選択して再生するため、シーンに入るたびに異なる演出を行うことができます。

パラメーターは以下の通りです：

* **filter** — `""`. このテキストを含む名前のアニメーションのみが対象となります。空欄の場合は、ページ上のすべてのアニメーションが対象となります。
* **1回再生** — `true`. 選択したアニメーションをループさせず、1回だけ再生します。

動作の仕組み： `AC.Animation:playRandom(UI, {{playOnce}}, "{{filter}}")` (`pageX/actionX.lua`); `animationAction.lua` `M:playRandom(UI, playOnce, filter)` が `UI.animations` から候補を収集し、再生済みのもの (`UI.playedAnimations`) を除外して、残りの候補から一つを開始します。

カタログではこのコマンドを `animation.playRandom` と呼んでいますが、このページでは旧名称を使用しています。

{{<img src="img/random-props.png" width="600">}}

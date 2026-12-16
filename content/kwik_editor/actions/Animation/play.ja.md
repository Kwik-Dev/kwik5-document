---
title: アニメーションを再生
weight: 10
summary: "Play Animationはアニメーションを最初から再生します。一方、[Resume Animation](resume.md)はアニメーションが一時停止した箇所から再生を続行します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 032d90f200240cde
translated_at: "2026-12-16"
---

アニメーションを再生

アニメーションを最初から再生します。これは、一時停止した箇所から再生を継続する [Resume Animation](resume.md) の対になる機能です。

パラメーターは以下の通りです：

* **target** — 再生するアニメーション (`_target`, `""`) で、クラスが登録された際の名称 (`<layer>_<class>`) です。

動作の流れ：`obj = UI.animations["{{target}}"]`の後に`AC.Animation:play(obj)`を実行します。`animationAction.lua`と`M:play(anim)`は、現在再生中のアニメーションを再開します。`0`から、トランジション用の`anim.from`、または通常のトゥイーン用の`anim.to`を実行できます。

{{<img src="img/play-props.png" width="600">}}

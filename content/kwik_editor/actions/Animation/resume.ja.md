---
title: アニメーションの再開
weight: 30
summary: "Resume Animationを使用すると、停止した時点からアニメーションを再開できます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 8446413d9494731f
translated_at: "2026-12-16"
---

アニメーションの再開

一時停止した位置からアニメーションを再開します。

パラメーターは以下の通りです：

* **target** — 再開するアニメーション（`_target`, `""`）。クラスに登録された名前で指定します。

動作の流れ：`obj = UI.animations["{{target}}"]`の後に`AC.Animation:resume(obj)`を実行します。`animationAction.lua` `M:resume(anim)`は、トランジションには`anim:resume()`を、トゥイーンには`anim.to:play()`を呼び出します。

{{<img src="img/resume-props.png" width="600">}}

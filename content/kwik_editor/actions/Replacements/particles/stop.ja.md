---
title: Sop Particles
weight: 20
summary: "Stop Particlesは、実行中のパーティクルエミッターを停止します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5d722be158ff249d
translated_at: "2026-12-16"
---

パーティクルを停止

実行中のパーティクルエミッターを停止します。

パラメーターは以下の通りです：

* **target** — エミッターが属するレイヤー (`_target`, `""`)

動作の流れ：`obj = UI.sceneGroup["{{target}}"]`、次に`AC.Particle:stopParticle(obj)`を実行します。`particleAction.lua`が`M:stopParticle(obj)`を呼び出し、`obj:stop()`を実行します。[Play Particles](play.md)と同様の登録のギャップが発生します。つまり、エミッターが名前付きのシーングループ内に存在しない状態になります。

{{<img src="img/stop-props.png" width="600">}}

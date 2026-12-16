---
title: パーティクルを再生
weight: 10
summary: "Play Particlesを使用すると、ページ上にパーティクルエミッターを開始できます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5b09e3745f699412
translated_at: "2026-12-16"
---

パーティクルを再生

ページ上にパーティクルエミッターを開始します。

パラメーターは以下の通りです：

* **target** — エミッターが属するレイヤー (`_target`, `""`)

実行プロセス：`obj = UI.sceneGroup["{{target}}"]`、次に`AC.Particle:playParticle(obj)`を実行します。`particleAction.lua`が`M:playParticle(obj)`を呼び出し、`obj:start()`を実行します。

既知の問題：`layer_particles.lua` は `display.newEmitter` を用いてエミッターを作成し、それをシーングループに挿入しますが、名前の登録が行われません。そのため、テンプレートから渡される `UI.sceneGroup[target]` は `start` を持たないディスプレイオブジェクトとなり、アクションが `attempt to call method 'start' (a nil value)` で失敗します (kwik5-plugin#44)。

{{<img src="img/play-props.png" width="600">}}

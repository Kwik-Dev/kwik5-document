---
title: アニメーションを一時停止
weight: 20
summary: "Pause Animationは、アニメーションを現在の状態で停止します。その位置を保持するため、[Resume Animation](resume.md) を使用してそこから再生を再開できます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 82d146f9409cf4d5
translated_at: "2026-12-16"
---

アニメーションを一時停止

アニメーションを現在の状態で停止し、その位置を保持します。これにより、[Resume Animation](resume.md) からその地点から再開できます。

パラメーターは以下の通りです：

* **target** — 一時停止するアニメーション（カタログ内の `_target` または `""`）を指定します。値には、レイヤー自体の名前ではなく、クラスが登録した名前である `<layer>_<class>` を使用してください。

動作の流れ：`obj = UI.animations["{{target}}"]`、次に`AC.Animation:pause(obj)` (`pageX/actionX.lua`) が実行され、`animationAction.lua` `M:pause(anim)` が `anim:pause()` を呼び出します。

既知の問題：`linear` クラスのアニメーションオブジェクトは、答えとして `play`、`resume`、`playRandom`、および `playSequential` を登録していますが、`pause` を持っていないため、このアクションによって `attempt to call method 'pause' (a nil value)` が発生します (kwik5-plugin#44)。

{{<img src="img/pause-props.png" width="600">}}

---
title: スプライトの一時停止
weight: 20
summary: "Pause Spriteを使用すると、実行中のスプライトシートアニメーションを一時停止できます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 31c8110cbbf0bb6b
translated_at: "2026-12-16"
---

スプライトの一時停止

実行中のスプライトシートアニメーションを一時停止します。

パラメーターは以下の通りです：

* **target** — シート（`_target`, `""`）を保持するレイヤーで、`UI.sceneGroup[<name>_sprite]`として解決されます。

動作の流れ：`obj = UI.sceneGroup["{{target}}_sprite"]`、次に`AC.Sprite:pause(obj)`を実行します。`spriteAction.lua`を実行すると、`M:pause(obj)`によってスプライトが一時停止します。

{{<img src="img/pause-props.png" width="600">}}

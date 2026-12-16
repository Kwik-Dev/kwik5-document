---
title: スプライトを再生
weight: 10
summary: "Play Spriteは、レイヤー上でスプライトシートアニメーションを再生します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: a8b8976f324dd72e
translated_at: "2026-12-16"
---

スプライトを再生

レイヤー上でスプライトシートアニメーションを再生します。

パラメーターは以下の通りです：

* **target** — シート（`_target`, `""`）を保持しているレイヤーです。テンプレートは `_sprite` を追加するため、参照されるオブジェクトは `UI.sceneGroup[<name>_sprite]`（スプライトシートクラスが登録する名前）となります。
* **sequence** — 再生するシーケンス

動作の流れ：`obj = UI.sceneGroup["{{target}}_sprite"]` の次に `AC.Sprite:play(obj, "{{sequence}}")` が実行されます。`spriteAction.lua` `M:play(obj, seq)` がそのシーケンスを開始します。

{{<img src="img/play-props.png" width="600">}}

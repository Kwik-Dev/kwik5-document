---
title: 乗算を停止
weight: 20
summary: "Stop Multiplierを使用すると、レイヤーのマルチプライヤータイマーが両方とも停止します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 6e579898ecf9ca7d
translated_at: "2026-12-16"
---

乗算を停止

レイヤーのマルチプライヤータイマーを両方停止します。

パラメーターは以下の通りです：

* **target** — 倍率レイヤー（`_target`, `""`）で、2つのタイマー（`UI.timers[<name>__multiplier0]`および`…1`）を使用します。

動作の仕組み：テンプレートは、まず `obj = UI.timers["{{target}}__multiplier0"]` / `AC.Multiplier:stop(obj)`、次に `…1` を順番に停止させます。そして `multiplierAction.lua` `M:stop(obj)` がそのタイマーを停止します。

{{<img src="img/stop-props.png" width="600">}}

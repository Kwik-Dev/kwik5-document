---
title: カウントダウンを開始
weight: 10
summary: "Play Countdownは、そのページ用に作成されたカウントダウンタイマーを実行します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: e8e5223cf32695dc
translated_at: "2026-12-16"
---

カウントダウンを開始

そのページ用に作成されたカウントダウンタイマーを実行します。

パラメーターは以下の通りです：

* **target** — カウンターの名前 (`_target`, `""`) です。カウンター自体は、クラスが `UI.timers[<name>__counter]` として登録したタイマーを指します。

動作の流れ：`obj = UI.timers["{{target}}__counter"]`の次に`AC.Countdown:play(obj)`を実行します。`countdownAction.lua`と`M:play(obj)`で開始されます。[Reset](reset.md)および[Stop](stop.md)と組み合わせて使用してください。

{{<img src="img/play-props.png" width="600">}}

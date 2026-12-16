---
title: 再生倍率
weight: 10
summary: "Play Multiplierは、レイヤーに紐付けられたマルチプライヤータイマーを開始します。このタイマーは、時間の経過とともに値をスケールさせるために使用されます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 4dea2ce6874e080b
translated_at: "2026-12-16"
---

再生倍率

レイヤーにアタッチされているマルチプライヤータイマー（時間をかけて値を変化させるタイマー）を開始します。

パラメーターは以下の通りです：

* **target** — 倍率レイヤー (`_target`, `""`) です。このクラスは `UI.timers[<name>__multiplier0]` と `…1` の2つのタイマーを登録し、その両方を開始します。

動作の仕組み：テンプレートは、まずルックアップとコールをそれぞれ `obj = UI.timers["{{target}}__multiplier0"]` / `AC.Multiplier:play(obj)`、次に `__multiplier1` に対して同様に行います。その後、`multiplierAction.lua` `M:play(obj)` がタイマーを開始します。

{{<img src="img/play-props.png" width="600">}}

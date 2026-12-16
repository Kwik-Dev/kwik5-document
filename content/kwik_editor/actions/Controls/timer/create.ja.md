---
title: タイマーを作成
weight: 10
summary: "Create Timerは、単発または繰り返し実行される名前付きタイマーを登録します。他のタイマーアクションでは、その名前を指定してタイマーを操作できます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 74b9b1b31a55d5f8
translated_at: "2026-12-16"
---

タイマーを作成

名前付きタイマーを登録します。タイマーは単発または繰り返し実行され、他のタイマーアクションからはその名前を指定して操作できます。

パラメーターは以下の通りです：

* **name** — `""`。タイマーの名前です。[Pause Timer](pause.md)、[Resume Timer](resume.md)、[Cancel Timer](cancel.md) が `UI.timers` 内で検索する名前であり、ページのモデルはこれを `timers` にリストする必要があります。
* **delay** — `""`. タイマーが最初に作動するまでの秒数です。
* **loop** — `0`. 繰り返し回数（`0` = 1回）
* **自動再生** — `true`. [Resume Timer](resume.md) の待機時間を設けず、すぐに再生を開始します。
* **on complete** — `""`. タイマーが作動したときにディスパッチされるイベント名です。

動作の仕組み： `AC.Timer:create(UI, "{{name}}", {{delay}}, {{loop}}, {{autoPlay}}, "{{onComplete}}")`; `timerAction.lua` `M:create(UI, name, delay, loop, autoPlay, onComplete)` が `timer.performWithDelay` を呼び出し、そのハンドルを `UI.timers[name]` として保存します。

カタログは文字列として `delay` 型になります。`M:create` はその値を1000倍するため、文字列の場合は変換されずにエラーが発生します。

{{<img src="img/create-props.png" width="600">}}

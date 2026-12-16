---
title: ページを再読み込み
weight: 110
summary: "Reload Pageは現在のページをリロードします。これにより、シーンを離れることなく状態をリセットできます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5e7cb8cd062a2eb1
translated_at: "2026-12-16"
---

ページを再読み込み

現在のページをリロードします。シーンを離れることなく、状態をリセットする方法です。

パラメーターは以下の通りです：

* **canvas** — `true`。また、ページのcanvasの状態をリセットします。

動作の仕組み： `AC.Page:reloadPage({{canvas}})`; `pageAction.lua` `M:reloadPage(canvas)` は、`canvas` が true のときに `app.reloadCanvas` を設定し、その後 `custom.commands.page_reload` へ移行します。

既知の問題：カタログのデフォルトの `canvas = true` を使用すると、`pageAction.lua:31` において `attempt to index global 'app' (a nil value)` が発生します。これは、モジュールが `Application.get()` ではなくグローバルの `app` を読み込むためです。`canvas = false` ではこのパスを回避しています (kwik5-plugin#44)。

{{<img src="img/reload_page-props.png" width="600">}}

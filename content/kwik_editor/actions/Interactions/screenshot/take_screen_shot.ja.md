---
title: スクリーンショットを撮る
weight: 40
summary: "Take Screen Shotは、現在表示されているページの画像を保存します。これは「このページをシェアする」機能の基盤となるコマンドです。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: e4725a59beed19bc
translated_at: "2026-12-16"
---

スクリーンショットを撮る

現在表示されているページを画像として保存します。「このページをシェアする」機能の基盤となるコマンドです。

パラメーターは以下の通りです：

* **title** — `""`. 確認画面に表示されるタイトルです。
* **message** — `""`. 確認画面に表示されるテキストです。
* **shutter** — `true`. カメラのシャッターアニメーションを再生します。
* **レイヤーを非表示にする** — 画像に含めないレイヤーのリストを指定します。

動作の仕組み：`AC.Screenshot:take("{{title}}", "{{message}}", {{shutter}}, { … })`。テンプレートは`hideLayers`を展開して`"{{name}}",`リストを作成します。`screenshotAction.lua` `M:take(title, pmsg, shutter, hideLayers, listener)`はファイルを保存し、リスナーを呼び出します。なお、このリスナーはテンプレートからは決して渡されない5番目の引数です。

{{<img src="img/take_screen_shot-props.png" width="600">}}

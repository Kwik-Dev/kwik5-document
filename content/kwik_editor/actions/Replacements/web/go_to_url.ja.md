---
title: URLへ移動
weight: 10
summary: "Go To URL を実行すると、デバイスのブラウザでウェブページが開きます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: eff0fe8cb57480c9
translated_at: "2026-12-16"
---

URLへ移動

デバイスのブラウザでウェブページを開きます。

パラメーターは以下の通りです：

* **url** — 開くためのアドレスです。テンプレートでは `system.openURL("{{url}}")` と引用されているため、モデル内でのエスケープ処理は不要です。

動作の仕組み：アクションクラスを介さずに直接 `system.openURL` へ実行されます。そのため、コマンドを `pageAction.lua` に登録する必要がなく、このクラスの他のアクションが動作していない場合でも機能します。

{{<img src="img/go_to_url-props.png" width="600">}}

---
title: 言語を設定
weight: 10
summary: "Set Languageは、ブックの言語を切り替えます。オプションでページをリロードすることで、新しい言語の文字列を反映させることができます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 879156b07ed4a678
translated_at: "2026-12-16"
---

言語を設定

ブックの言語を切り替え、必要に応じてページをリロードして新しい文字列を反映させます。

パラメーターは以下の通りです：

* **lang** — `""`. 切り替え先の言語コード。
* **reload** — `true`. 切り替え後に現在のページをリロードします。

動作の仕組み： `AC.Language:setLanguage(UI, "{{lang}}", {{reload}})`; `languageAction.lua` `M:setLanguage(UI, lang, reload)` はページ上のコードを保存し、`reload` が設定されると `composer.gotoScene("page_reload")` を通じてリロードを行います。

そのシーン名を知っておく価値は十分にあります。これは [Reload Page](../../Page/reload_page.md) で使用されるリロードとは異なり、`custom.commands.page_reload` を経由します。`page_reload` シーンがないブックの場合、`module 'page_reload' not found` がログに記録されます (kwik5-plugin#44)。

{{<img src="img/set_language-props.png" width="600">}}

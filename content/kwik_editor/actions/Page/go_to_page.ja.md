---
title: ページへ移動
weight: 30
summary: "Go To Pageは、オプションのトランジションを指定してブックの別のページを開きます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 053d38b0f1f7ad0a
translated_at: "2026-12-16"
---

ページへ移動

オプションのトランジションと共に、ブックの別のページを開きます。

パラメーターは以下の通りです：

* **page name** — `""`. ターゲットページ。ページ名に加えて、`next`および`previous`も指定可能です。
* **effect** — `""`. トランジション名;
* **delay** — `0`. 切り替えまでの待機時間（秒）
* **duration** — `0`. トランジションの長さ。

動作の仕組み： `AC.Page:gotoPage("{{pageName}}", "{{effect}}", {{delay}}, {{duration}})`; `pageAction.lua` `M:gotoPage(pageName, effect, delay, duration)` がブックのページリストに対して `next`/`previous` を解決し、それらのオプションを指定して `composer.gotoScene` を呼び出します。

{{<img src="img/go_to_page-props.png" width="600">}}

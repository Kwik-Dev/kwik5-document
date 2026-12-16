---
title: 製品を購入する
weight: 10
summary: "「Buy Product」をクリックすると、製品の購入フローが開始されます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: e8271a99b19f73ae
translated_at: "2026-12-16"
---

製品を購入する

製品の購入フローを開始します。

パラメーターは以下の通りです：

* **product** — `Solar2D/components/store/model.lua` からのプロダクトキー

動作の仕組み：アクションが `AC.Purchase:buy("{{product}}")` を実行すると、`purchaseAction.lua` `M:buy(product)` がプロジェクトの `components/store/IAP.lua` に購入をリクエストします。Simulator では iap_badger がデバッグモードで動作し、どのストアのレスポンスを擬似的に返却するかを尋ねます。実機では、実際のストアに接続されます。

知っておくと役立つ情報：

* このクラスは、アクションパネルの **Interactions → Purchase** から利用できます。以前は `resources/template/commands/model.lua` の `M.menu` でコメントアウトされていたため、古いプロジェクトでは表示されませんでした。
* 購入しただけで自動的にインベントリに追加されるわけではありません。iap_badger が完了したトランザクションをプロジェクトに渡し、`components/store/IAP.lua` がそれを書き込みます。そのファイルが存在しない場合、アクションは診断結果を出力して終了します。
* 製品の購入済み状態になった際に購入ボタンを非表示にするには、ボタンのインタラクションで `product` と `buyProductHide` を設定してください。詳細は [In-App Purchase]({{% relref "/tutorial/in_app_purchase" %}}) を参照してください。

{{<img src="img/snapshot 0047.jpg" width="300">}}

---
title: 製品を復元
weight: 20
summary: "Restore Productsは、アカウントですでに購入済みのアイテムを復元するようストアにリクエストします。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 4abf383249c17abe
translated_at: "2026-12-16"
---

製品を復元

アカウントですでに購入済みのアイテムを復元するよう、ストアにリクエストします。

パラメーターは以下の通りです：

* 使用されていません。カタログでは `_target` と宣言されていますが、レンダラーは `AC.Purchase:restore()` と `purchaseAction.lua` を出力します。`M:restore()` は引数を取りません。restore はアカウント全体に適用されるため、宣言されたキーが呼び出しに到達することはありません。

動作の仕組み：`M:restore()`はプロジェクトの`components/store/IAP.lua`に対して`restorePurchases`（または定義されている`restore`）を要求し、それがiap_badgerのrestoreを呼び出します。Simulatorでは、iap_badgerがどのリストアレスポンスを擬似的に作成するかを尋ねてくるので、**Restore products**を選択してください。実機では、ストアに接続して復元されたすべてのトランザクションをプロジェクトに返し、プロジェクトがそれらをインベントリに書き込みます。

補足事項：このクラスは **Interactions → Purchase** から利用可能です。[Buy Product](buy_product.md) と同様に、以前はアクションパネルに表示されていませんでした。復元できる製品は `Solar2D/components/store/model.lua` に記載されている非消耗品です。詳細は [In-App Purchase]({{% relref "/tutorial/in_app_purchase" %}}) を参照してください。

{{<img src="img/snapshot 0048.jpg" width="500">}}

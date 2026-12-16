---
title: アプリ内課金（ページロック）
weight: 31
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 832efb7b55faa64e
translated_at: "2026-12-16"
---

## アプリ内課金：ページを販売する

kwik4のチュートリアル [Page Lock & Unlock with In App Purchase](https://kwiksher.com/doc/kwik_tutorial/page_controls/in_app_purchase/) では、以下の4つの要素について説明しています。**Simple Unlock**製品の収益化（Monetization）タブ、ページごとの**In-App Unlock**プロパティ、`Buy Product` / `Restore Product`ボタン、そしてデバイスビルド時に編集するプロジェクトごとの2つのファイル（`components/store/model.lua`および`components/store/IAP.lua`）です。

Kwik 5には4つの機能すべてが備わっていますが、カタログとロックはパネルではなくテーブルとして記述されています。このページはウォークスルー用です。各アクションのリファレンスについては、[Buy Product]({{% relref "/kwik_editor/actions/Interactions/monetization/buy_product" %}}) および [Restore Products]({{% relref "/kwik_editor/actions/Interactions/monetization/restore_product" %}}) を参照してください。

**現在利用可能な機能：** 製品カタログ、ページのロック、両方の操作、購入ボタンの非表示、および以下のサンプル。**実装予定（未実装）：** エディタ内の収益化*パネル* — カタログは編集可能なファイルです（詳細は[こちら](#why-a-file-and-not-a-panel)を参照）。

ストアには、すべてのプロジェクトの `Solar2D/lua_modules` に同梱されている標準の Solar2D ライブラリ [iap_badger](https://happymongoose.co.uk) が用意されています。

## 実践的な例題

`kwik5-sample-actions`には、3つのページ、ストア、そしてロックが含まれる**Page-IAP**のブックが入っています。このプロジェクトを開いて手順を確認するか、以下の3つのファイルを自分のプロジェクトにコピーして使用してください。

| シーン | 役割 | コマンド |
| --- | --- | --- |
| `page01` | 無料ページ、`SHOP >` | `toShop` (gotoPage) |
| `page02` | ショップ： `OPEN PAGE 3`, `BUY PAGE 3`, `RESTORE` | `toLocked`, `buyPage03` (purchase.buy), `restorePurchases` (purchase.restore) |
| `page03` | 販売ページ | `backToPage`; そのモデルは`unlock`を搭載しています |

購入手続きを開始する前のショップ画面：

{{<img src="./img/iap-01-shop.png" width="520" class="popup-image">}}

### 1. 製品一覧 — `Solar2D/components/store/model.lua`

販売するアイテムごとに1つのエントリーを作成してください。ページロックと「製品を購入」のアクション名が重要になります。これら3つの文字列は、App Store Connect、Play Console、およびAmazonで作成するIDです。

```lua
M.products = {
  page03 = {
    type = "non-consumable",
    apple  = "com.example.book.page03",
    google = "com.example.book.page03",
    amazon = "com.example.book.page03",
  },
}
```

同一のファイルには、インベントリのファイル名、ハッシュ `salt`、`debug`、および購入/復元のアラートテキストが格納されています。**出荷用ビルドごとに `salt` を変更してください**。他のデバイスからコピーされたインベントリファイルによるコンテンツの付与を防ぐには、この変更が唯一の手段となります。

### 2. ページをロックする — ページモジュール内の `unlock`

`App/<book>/page03.lua`:

```lua
local scene = require('controller.scene').new(sceneName, {
    components = { ... },
    commands   = { "backToPage" },
    -- product: a key from components/store/model.lua
    -- redirect: where a reader who does not own it is sent
    -- delay: seconds the page stays on screen first (default 0.5)
    unlock = { product = "page03", redirect = "page02", delay = 0.6 },
})
```

ページが画面に表示されると、`components/kwik/page_unlock.lua`はストアに対して`product`を所有しているかどうかを確認します。所有していない場合、`delay`秒後に読者は`redirect`へとリダイレクトされます。このとき、ページは一瞬だけ表示されます（これは従来のkwik4の挙動と同じです）。また、`redirect`（または`hideGroup = true`）がない場合は、ページグループが非表示になり、何も表示されません。

`page03` 自体には `BACK` ボタンしか含まれていません。このロックは南京錠の画像ではなく、巻き戻しを意味しています。

{{<img src="./img/iap-02-locked.png" width="520" class="popup-image">}}

2つのエラーについては、意図的に致命的なエラーとはしていません。ストアを経由せずに `unlock` を宣言したプロジェクトの場合、ページを表示したまま診断結果を1つ出力します。これは、購入できないページで読者を足止めしてしまうことは、保護されていないページを表示することよりも問題であると判断したためです。

エディタはこのブロックをページモデルからレンダリングします（`models/<page>/index.json`は同じ`unlock`テーブルを保持しています）。そのため、ページを再レンダリングしてもロックは維持されます。

### 3. ボタン

アクションパネルの *Interactions* にある **Purchase** クラスが、その2つのアクションです。

| コマンド | パラメーター | レンダリング結果： |
| --- | --- | --- |
| 製品を購入する | `product` — カタログ内のキー | `AC.Purchase:buy("{{product}}")` |
| 製品を復元 | 翻訳対象のテキストを入力してください。 | `AC.Purchase:restore()` |

エディタ上では、Button、canvas、Screenshotの横に`Purchase`と表示されます。これら2つのコマンドは、以下の単一のクラスから提供されています。

{{<img src="./img/iap-ed-01-purchase-class.png" width="720" class="popup-image">}}

アクションコマンドを選択すると、そのパラメータが開きます。`buyPage03`は一つのコマンド（`purchase.buy`）であり、一つのパラメータを受け取ります。

{{<img src="./img/iap-ed-02-action-props.png" width="720" class="popup-image">}}

購入ボタンには独自のプロパティが2つあります。これらはコマンドではなく、ボタンの*interaction*（レイヤーをクリックし、interactionパネルを開きます）に対して設定されます。

* `product` — 販売されているカタログキー
* `buyProductHide` — `true` は、その製品がインベントリにある場合、ボタンを非表示にします。

{{<img src="./img/iap-ed-03-button-props.png" width="720" class="popup-image">}}

これらは、インタラクションパネルにリストされているテーブルである `properties` 内の生成されたモジュールに書き込まれ、`components/kwik/layer_button.lua` がそこからそれらを読み取ります。これが、ページを所有した後にショップの「Buy」ボタンが消える仕組みの全容です。

{{<img src="./img/iap-03-shop-bought.png" width="520" class="popup-image">}}

### 4. その他の2つのプロジェクトファイル

| ファイル | 編集内容 |
| --- | --- |
| `model.lua` | カタログ — プロダクトキーとストアID |
| `IAP.lua` | `init`、`buy`、`restore`、`isUnlocked`。塩と`debug`は`model.lua`に由来します。 |
| `view.lua` | ローディングスピナーとアラート |

このプラグインが通信するのは `IAP.lua` (`components.store.IAP`) のみであるため、これらはプロジェクトファイルとなります。つまり、IDとソルトはプロジェクトおよびビルドごとに個別に生成されます。

`iap_badger` 自体がインベントリを書き込むわけではなく、完了した各トランザクションをプロジェクトに渡します。`IAP.lua` は、`<product>` と kwik4 の `unlock_<product>` の両方に2回書き込みます。これは、kwik4 のプロジェクトでは両方の綴りが使用されていたためです。どちらの綴りでも、ページがアンロックされ、購入ボタンが非表示になります。

## シミュレーター、次に実機

シミュレーター `iap_badger` では常にデバッグモードで動作します。購入を行うと、どのストアレスポンスを擬似的に返却するか（**Successful** / Cancelled / Failed）を尋ねるアラートが表示され、復元（restore）を行う際は、どの復元レスポンスを擬似的に返却するかを尋ねられます。その場合は *Restore products* を選択してください。課金は発生せず、ストアアカウントも必要ありません。

サンプルを見るには：

1. `env.book = "Page-IAP"`と`env.page = "page02"`を使用した`kwik run .`。
2. **BUY PAGE 3** をタップ → *成功*。スピナーが表示され、アラートで確認された後、**BUY PAGE 3** が消えます。
3. **OPEN PAGE 3** をタップすると、`page03` が保持されます。
4. *Files → Show Project Sandbox* から `kwik5-store.txt` を削除すると、**OPEN PAGE 3** によってショップまで巻き戻ります。**RESTORE** → *Restore products* を実行すると、ページが復元されます。

出荷前に、`model.lua`で`debug = false`を設定し、製品IDを置換してから`salt`を変更してください。

クリックではなく、時間で測定された同様のウォークスルーは `Scripts/verify-iap.sh`: です。

```
store: IAP=loaded catalogue.page03=com.kwiksher.sample.page03 canMakePurchases=true PASS
lock rewind: current=page02 (want page02) PASS
buy hidden: buyBtn.alpha=0 (want 0) PASS
```

購入および復元の*アラート*には手動操作が必要となるため、スクリプトはストアのコールバック（`IAP:grant`、`IAP:simulateRestore`）と同じインベントリ書き込みを実行します。上記のクリック操作が、その手動プロセスに該当します。

## なぜパネルではなくファイル形式なのですか？

kwik4では、製品データはエディターのタブに、saltやdebugスイッチは手動で編集するLuaファイルに保存されていました。つまり、同じビルドに対して2つの管理場所が存在しており、デバイスごとのビルドを行うたびに、チュートリアルでどちらかを編集するよう説明しなければなりませんでした。現在はカタログそのものがファイルとなっているため、管理場所は `Solar2D/components/store/model.lua` の1箇所に集約されています。そもそも、ビルドごとの値（ストアID、salt、 `debug`）はプロジェクトに属するものであり、パネルがそれらをファイルに書き込む必要があったはずだからです。

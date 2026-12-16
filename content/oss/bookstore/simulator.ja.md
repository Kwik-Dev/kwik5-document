---
title: シミュレーター
weight: 6
aliases:
  - "/advanced/bookstore/simulator/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 7df6fd4387ecefa0
translated_at: "2026-12-16"
---

シミュレーターおよび実機ビルド

## シミュレーターで実行
* このプロジェクトの `kwik run` をロードすると、`env.book = "bookTOC"` を使用した `Solar2D/main.lua`（`env.page = "library"`）が表示されます。ブックアイコンをタップすると、購入ダイアログ（IAP オーバーレイ）が開きます。
* Files > Show Project Sandbox から、ダウンロードした zip ファイルと bg.png を確認できます。
* 状態を最初からリフレッシュしたい場合は、Sandboxフォルダ内のファイルを削除してください。インターネットから取得したファイルがキャッシュされるため、TemporaryFilesをクリアする必要があります。

## デバイス向けにビルド

シミュレーターですべての動作を確認した後、プロジェクトが使用しているストアに応じて、以下の2つの要素に実際の値が適用されます。

**このサンプル — 本屋。** ノブは `Solar2D/App/bookstore.lua` にあり、`components/store/` にはありません。

* `model.debug = false` — ストア独自のフラグです。`true` は、デバイス上で iap_badger のエラーを引き起こす原因にもなります。
* `model.books[*].productNames` — Apple、Google、Amazonの各ブックに登録されている識別子です。バージョン管理されたストア（[Book Versions]({{% relref "versions.md" %}}) を参照）では、ブックごとに1つの製品が登録されます。言語は製品IDの一部ではなく、ダウンロードURLの一部として扱われます。
* `model.URL` — 独自のサーバーを指定してください。そうしないと、ストアがアセットを `localhost` に要求してしまいます。

```lua
-- Solar2D/App/bookstore.lua
model.debug = false
model.URL = "https://example.com/bookshop/"

model.books = {
  bookFree = {
    name = "bookFree",
    versions = {},
    -- …
    productNames = { apple = "com.example.book.bookFree", google = "com.example.book.bookFree", amazon = "com.example.book.bookFree" },
  },
}
```

購入プロセスは、このブックストアモデルによって制御されるプラグイン（`controller/IAP.lua`）内にあります。これは、`model.books`から構築されたカタログを使用するiap_badgerを利用しています。

**ページロック形式のプロジェクト — `Solar2D/components/store/`。** ブックの販売（ページごとの `unlock = { product = … }` や「製品を購入」インタラクション）ではなく、*ページ*のロックを解除するプロジェクトの場合、識別子と iap_badger ソルトはプロジェクトファイルとなり、`components/store/` に保持されます。

* `Solar2D/components/store/model.lua` — `products.<key>.apple` / `.google` / `.amazon`, `salt`（出荷用ビルドごとに変更してください：iap_badger はこれを使用してインベントリファイルのハッシュ値を生成します。これにより、他のデバイスからコピーされたインベントリによってコンテンツが付与されるのを防ぎます）および `debug = false`。
* `Solar2D/components/store/IAP.lua` — `model.lua`から`catalogue`、`filename`、`salt`、`debugMode`を読み取ります。デバイスビルド用に編集する必要はありません。

```lua
-- Solar2D/components/store/model.lua
M.salt = "change-me-per-shipping-build"
M.debug = false

M.products = {
  page03 = {
    type = "non-consumable",
    apple  = "com.example.book.page03",
    google = "com.example.book.page03",
    amazon = "com.example.book.page03",
  },
}
```

書店にはそのフォルダは必要ありません。2つの購入パスは異なるコード（`components.bookstore.controller.IAP` と `components.store.IAP`）であり、そのうちの片方しか有効ではないためです。

---
title: 手順
weight: 2
aliases:
  - "/advanced/bookstore/steps/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: e3e6ab1bbc250bec
translated_at: "2026-12-16"
---

`kwik new` から、レンダリング、ダウンロード、およびブックの切り替えが可能なストアに至るまでの10ステップです。各ステップには、そのファイルの詳細を表示するページが、その下または横に記載されています。

1. **プロジェクトを作成します。** `kwik new kwik5-sample-bookstore` を実行してから `kwik install` を実行し、`Solar2D/lua_modules/kwiksher/` が CLI のプラグインと一致するようにします（`Solar2D/lua_modules` は gitignore されているため、プラグインはベンダー管理ではなくインストールによって提供されます）。
2. **TOCのページを描画します。** `Photoshop/bookTOC/library.psd`（グリッドおよび各ブックのプレート）と `dialog.psd`。ストアが各ブックの後に検索するすべてのプレートに名前を付けます：`bookFreeIcon`、`bookOneIcon` — `{{bookName}}Icon`のプレースホルダーは、ブックごとに1回展開されます。
3. **ブックを描画します。** ブックアプリごとに1つのフォルダを作成します — `Photoshop/bookFree/page1.psd` から `bookOne/page2.psd` まで。各フォルダには `bg` と、各ページに必要な要素が含まれます。`Photoshop/bookTOC/textLabels.psd` にはプレートとしてのテキスト、`page_custscene.psd` にはカットシーンのスクリム / スピナー / ローディングテキスト、そして `libraryFilter.psd` にはフィルターバーが格納されます。
4. **リストからプレートのみのPSDを自動生成し、カットします。** ステップ3にある、ドラフトが存在しない3つのPSDは、手動ではなくYAMLのレイヤーリストから作成されます。

   ```bash
   kwik script run create_layered_psd Photoshop/bookTOC/libraryFilter/page.layers.yaml \
                                   Photoshop/bookTOC/libraryFilter.psd
   python3 Scripts/cut_plates.py Photoshop/bookTOC/png \
                                 Solar2D/App/bookTOC/assets/images/textLabels
   python3 Scripts/library_filter_layers.py      # the filter bar: images + its 5 layer files
   ```

テキストレイヤーは `padding_x`/`padding_y: 0` および `line_height: 1.0` をパスしている必要があります。そうでない場合、ラスタライザによって、56 px のプレート内で単語が約 13 px まで縮小されてしまいます。
5. **モデルの入力** `Solar2D/App/bookstore.lua` を使用するには、**まず** `components.bookstore.index` が必要です（共有モデルに独自のサンプル設定を書き込みます）。その後、各ブックごとに `TOC`、`LIBRARY_PAGES`、`DIALOG_PAGES`、`URL`、および 1 つの `model.books` エントリを設定します。このプロジェクトは単一言語であり、`env.lang` が空であるため、ここでの検索キーは `""` となります。
6. アプリを対象に向けてください。`Solar2D/main.lua`: `env.book = "bookTOC"`, `env.page = "library"`, `env.lang = ""`; `env.mode == "development"`の設定で`env.props.scale = 2`と`httpServer = true`を指定します。各ページは1920×1280 PSDピクセルで構成されているため、`scale = 1`はページ全体をウィンドウ中央に半分のサイズで描画し、空白のページとして読み込みます。
7. **Glueコードの作成** — プラグインには含まれていない部分（`components/bookstore/**`はバイトコードです）を記述します：

| ファイル | 機能について |
| --- | --- |
| `App/bookstoreStatus.lua` | `statusOf` / `statusLine` / `booleans` / `pending` / `downloadAll`、および `reconcile` を設定することで、取得したブックが `saved` として読み込まれます。 |
| `App/bookstoreFilter.lua` | ライブラリの「すべて / ダウンロード済み / 未購入」フィルターが、そのページのブックレイヤーに適用されます |
| `App/bookstoreScroll.lua` | 既存のオブジェクト（テーブルの行やライブラリのグリッドなど）をスクロールして表示するビュー |
| `App/bookstoreNav.lua` | `open(book)`: カットシーンの後、`appName` **と** `gotoPage` を使用したストア独自のスイッチイベントを実行します |
| `components/{table,cutscene}/page/*.lua` | テーブルビューとオープンブック画面のすべてのセルは、プリレンダリングされた画像です。 |

8. **ブックショップのパッケージ化と配信** `kwik bookserver pack bookFree bookOne` は `BookServer/bookshop/<book>/…` を書き込みます。すべての zip ファイルは、そのページ（`page1/bg.png`）をルートにする必要があります。そうしないと、ランタイムがアセットを `Application Support/<book>/` に移動できません。配信方法については、ショップが商品を販売しているかどうかによって異なります。

**無料の公開ショップ** — `model.URL` は `/bookshop/` で終わる必要があります：

   ```bash
   python3 -m http.server 8080 --directory BookServer
   ```

**有料のブックを販売するショップ**では、2つ目のオリジンと認証情報が必要になります。`model.URL` だけではストアからヘッダーが一切送信されず、`productNames` は見た目上のものに過ぎないためです。`assets.json` からURLを読み取った者は、誰でもzipファイルをダウンロードできてしまいます。推奨されるホスト構成は、**Cloudflare R2 とその手前に配置する Worker** です。これにより、バケットはプライベートな状態に保たれ、ブックの `auth` フックが送信するトークンを Worker が検証する仕組みになります。

   ```bash
   # 1. the buckets, once per account (needs Workers R2 Storage: Edit, or R2 → Create bucket)
   npx wrangler r2 bucket create bookshop-sandbox      # `bookshop` for production

   # 2. upload the packed tree — the object key is the request path minus its leading slash
   cd BookServer
   for f in $(find bookshop -type f); do
     npx wrangler r2 object put "bookshop-sandbox/$f" --file "$f" --remote
   done
   cd ..

   # 3. the Worker: [[r2_buckets]] binding BOOKS -> bookshop-sandbox, plus the key it verifies
   openssl rand -hex 32 > .deploy-secret               # the secret itself; never commit or echo it
   npx wrangler secret put AUTH_SECRET                 # paste that value at the prompt
   npx wrangler deploy                                 # -> https://<worker>.<account>.workers.dev
   ```

   ```lua
   -- 4. App/bookstore.lua — `url` is the PREFIX; the store appends <book><version>/
   model.books.bookOne = {
     url  = "https://kwik-bookshop.<account>.workers.dev/bookshop/",
     auth = function(book) return { Authorization = "Bearer " .. mint(book) } end,
   }
   ```

Workerは、ヘッダーに `Authorization` が含まれない場合は **401** を返します（リトライは行われません。この状態は「未購入」ではなく、ブックが「アクセス不可」であることを意味します）。トークンが拒否または期限切れの場合は **403** を返し（ストアは再度 `auth()` を呼び出し、**ちょうど1回だけ**リトライします）、オブジェクトが実際に存在しない場合は **404** を、それ以外の場合は **200** を返します。バケットにはライフサイクルルールを設定しないでください。期限切れのブックとは、お客様がダウンロードできなくなったブックを指します。Solar2D には HMAC-SHA256 がないため、`auth()` は独自のエンドポイントからトークンを取得するか、あるいは `headers` が静的なトークンを保持する必要があります。

サンプルには、完全なコントラクト、バケットのレイアウト、および動作するWorkerが含まれています：`kwik5-sample-bookstore/cloudflare/` — Worker、`mint.mjs`、`upload.sh`、`wipe-bucket.sh`、`check-contract.sh`、および専用のREADME。リファレンスは [Book Server]({{% relref "server.md" %}}) → *プライベートな本屋* です。
9. **実行してください。** `kwik run` → `MainMap.ThumbnailDisplayed`、両方のカバー、ステータスライン。カバーをタップすると購入ダイアログが表示され、ステータスラインをタップするとテーブルが表示されます。行の名前をタップするとカットシーンが再生されます。ウィンドウの形状が正しくなかったり、ページが切れてしまったりする場合は、960×640のスキン `kwik script run --script Scripts/editor_skin.py editor_skin` をインストールしてください。
10. **出荷前に必ず確認してください。** `kwik book list`, `kwik asset check` for `bookTOC` およびすべてのブック
    `kwik run` with no Lua error, and one download end to end: `downloadAll` →
    `bookFree/copyright.txt` → the status line flips to `saved`. A gated book adds two checks of its
    own: an `expired` token answers `403` once and then downloads, and removing the `Authorization`
    header answers `401` with **no** retry. Clear the sandbox first (see *Solar2D simulator* below) or
    the book looks already current.

バージョン管理されたストア（言語ごとに1つのライブラリとダイアログ、そしてブックと言語の組み合わせごとに1つのブックアプリを用意する構成）は、`""`の代わりに`en` / `jp`のルックアップを使用するだけで、[Book Versions]({{% relref "versions.md" %}})と同じ10ステップの手順で行えます。

---
## プロジェクトフォルダ

* Photoshop — PSDソースファイル。ブックごとに1つのフォルダ、ページごとに1つのPSD（`bookTOC`, `bookFree`, `bookOne`）

  - ブックの目次
    * library.psd
        * bg, rect3 … rect12 (ライブラリのグリッド)
        * filterBar, filterOn, filterAll, filterDownloaded, filterNotPurchased (ライブラリの
          filter bar — assembled from `libraryFilter.psd`, see below)
        * bookFreeIcon, bookOneIcon (ブックごとに1つ — `{{bookName}}Icon` プレースホルダー、展開済み)
        * ブック1のラベル
        * ダウンロード
        * 保存ボタン
        * テキストを保存中
        * 購入ボタン
        * 復元ボタン
    * dialog.psd
        * 背景
        * bookFreeIcon, bookOneIcon
        * ダウンロード
        * 保存ボタン
        * テキストを保存中
        * 購入ボタン
        * 情報テキスト
        * hideOverlayBtn - bookTOC (continued)
    - textLabels.psd テキストをプレートとして使用（ライブラリおよびカットシーンで使用）
    - page_custscene.psd - 絵本を開く画面のスクリム / スピナー / ローディングテキスト - bookFree
    - page1.psd
    - page2.psd
    - page4.psd
    - canvas.psd - bookOne
    - page1.psd
    - page2.psd

* Solar2D

  * main.lua — アプリが起動するブックとその最初のページ

    ```lua
    env.book = "bookTOC"
    env.page = "library"
    ```

  * App/bookTOC/index.lua — TOCブックのシーンリスト

    ```lua
    local scenes = {
      "library",
      "dialog",
    }
    return scenes
    ```

    In Kwik 5 a page is `App/<book>/<page>.lua` at the book root; the layer files and the
    `page/` adapter stay under `App/<book>/components/<page>/`. The runtime still accepts the
    older `components/<page>/index.lua` as a fallback, which is the shape the draft used.

  * App/bookstore.lua — ストアのモデル（`components/bookstore/model.lua`ではありません）

    Host URL of yours if you set up your own server. It is fetched as
    `<URL><book>/assets.json`, so it must stay a string.

    ```lua
    require("components.bookstore.index") -- the plugin's example config, loaded first
    local model = require("kwiksher.kwik").model

    model.URL = "http://localhost:8080/bookshop/"
    model.TOC = "bookTOC"
    model.LIBRARY_PAGES = { en = "components.library", [""] = "components.library" }
    model.DIALOG_PAGES = { en = "components.dialog", [""] = "components.dialog" }
    ```

    books model — one entry per book the store lists. `versions = {}` means a single
    version with no language variants; the storefront then looks up `<book>Icon` and
    `<book>_<lang>` in the page's scene group. `isOnlineImg` makes the icon come from the server,
    `isDownloadable` marks the book as an asset download.

    ```lua
    model.books = {
      bookFree = {
        name           = "bookFree",
        versions       = {},
        titles         = { en = "Book Free", [""] = "Book Free" },
        descriptions   = { en = "The free book", [""] = "The free book" },
        isFree         = true,
        isOnlineImg    = true,
        isDownloadable = true,
        image          = "App/bookFree/assets/images/page1/bg.png",
        productNames   = { apple = "bookFree", google = "bookFree", amazon = "bookFree" },
      },
      bookOne = {
        name           = "bookOne",
        versions       = {},
        titles         = { en = "Book One", [""] = "Book One" },
        descriptions   = { en = "The paid book", [""] = "The paid book" },
        isFree         = false,
        isOnlineImg    = true,
        isDownloadable = true,
        image          = "App/bookOne/assets/images/page1/bg.png",
        productNames   = { apple = "bookOne", google = "bookOne", amazon = "bookOne" },
      },
    }
    ```

* BookServer * (パッカー — テンプレート内では `BookServer/compress_assets/`、現在は `kwik bookserver pack`)

     compress and copy each assets of books to the BookServer/bookshop folder with assets.json

     edit the book table and run it with Solar2D simulator

     ```lua
     local books = {
      {project = "bookFree", serverFolder = "bookFree"},
          {project = "bookOne", serverFolder = "bookOne"},
      }

      local onLineImages = {
        {project = "bookFree", serverFolder = "bookFree", image = "assets/images/page1/bg@4x.png"},
        {project = "bookOne", serverFolder = "bookOne", image = "assets/images/page1/bg@4x.png"},
      }
    ```


  - bookshopフォルダ — ブックごとに1つのディレクトリを作成し、その中にストアが取得するzipファイルとマニフェストを格納します

    ```
    BookServer/bookshop/bookFree
      assets.json          { "<assetDir>": [ { "<page>": {date,size} }, … ] }
      bg.png               the online thumbnail (page1 bg@4x)
      images/page1.zip  page2.zip  page4.zip
      audios/long.zip  short.zip  sync.zip
    BookServer/bookshop/bookOne
      assets.json  bg.png  images/page1.zip  page2.zip  audios/…
    ```

    `kwik bookserver pack` writes that tree — the Solar2D app the template shipped
    did the same job with the Simulator — so a plain static server is enough:

    ```bash
    kwik bookserver pack bookFree bookOne
    python3 -m http.server 8080 --directory BookServer
    curl http://localhost:8080/bookshop/bookFree/assets.json
    ```

---
## Solar2D シミュレーター

メニュー > サンドボックスフォルダを表示

初期状態に戻すには、以下のフォルダを削除する必要があります。
    * アプリケーションサポート
    * ドキュメント
    * 一時ファイル

デバイスビルドを行うには、Apple、Google、またはAmazonから取得した有効なプロダクトIDを設定する必要があります。IAPデバッグモードを使用する場合は、各フィールドに同じ名前の値を設定してください。



### デバッグモード

> IAP バッジ https://github.com/happymongoose/iap_badger

App/bookstore.lua の debug を **true** に設定してテストする場合、productNames にはダミーの書籍名を設定する必要があります。

Apple、Google、Amazonの公式製品名は使用しないでください。公式のIDを使用すると、デバッグモードでブック名が返されず、IAPが正しく動作しなくなります。

  ```lua
    productNames = {apple = "bookFree", google = "bookFree", amazon = "bookFree"},
  ```
---
## build.settings

### iOS
**https**ではなく**http**サーバーを使用する場合は、build.settingsでドメインを設定してください。

NSExceptionDomains

https://docs.coronalabs.com/guide/hardware/appleATS/index.html


### Android

* config.lua に Google のライセンスキーが必要です
* build.settings に権限の設定が必要です




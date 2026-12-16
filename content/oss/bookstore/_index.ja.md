---
title: ブックストア
weight: 40
aliases:
  - "/advanced/bookstore/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 61ec7323ec51593f
translated_at: "2026-12-16"
---

ブックストア

KwikのBookstoreモジュールは、Appフォルダ内の複数のブックを管理します。各ブックのアセットは、お客様のサーバーからダウンロード可能です。

有料の書籍を販売する書店には、独自のオリジンと認証情報が必要です。実務的には、Workerを介したプライベートなバケット構成を意味します。これについては [Book Server]({{% relref "server.md" %}}) で詳しく解説しています。*プライベートな書店*：Cloudflare R2 buckets、ストアが期待する401/403/404/200のコントラクト、そして `url` / `headers` / `auth` フィールドについて説明します。


<img src="{{< ref-img "./img/kwik5-library-psd.png" >}}" width="800" class="popup-image">

このセクションが構築するストア、`kwik5-sample-bookstore/Photoshop/bookTOC/library.psd` のライブラリ ページです。（以前ここに表示されていた2024年のスクリーンショットは、PSDが存在しないモックアップでした。）

実行中のアプリ内の同じページを、要素ごとに示します（数字は各図の横にある凡例のコールアウトです）：

<img src="{{< ref-img "./img/kwik5-library-elements.png" >}}" width="900" class="popup-image">

現在のライブラリのページが提供している機能と、ストアに求められる要件との違い：

- [x] **ブックのステータス** — ストアのロジック内（`smc/bookstoreFSM.lua:87-127`）では、`isPurchased`（`IAP.getInventoryValue("unlock_" .. name)`、または`isFree`）と`isDownloaded`（`downloadManager.hasDownloaded`、つまりアプリの Application Support フォルダ内の `<book><version>/copyright.txt`）によって管理され、タップ時の分岐が決定されます。リーダーにはラベルとしてではなく、*サムネイルにどのボタンが表示されているか*（`view/thumbnailUtil.lua:70-82`）として表示されます。サンプルでは、以下の行でも示されています。ライブラリのページには `statusTxt` レイヤー（`dynamictext`）があり、`Solar2D/App/bookstoreStatus.lua` は同じ3つのコールからその内容を埋めます — `statusOf(book, version)` → `saved | update | get | buy`、`statusLine()` → テキスト、`pending()` → 購入済みだがデバイスにないブック：

  <img src="{{< ref-img "./img/kwik5-library-status.png" >}}" width="700" class="popup-image">

このラインはランタイムの `display.newText()` ではなく、*ページレイヤー*です。レイヤーはページ独自の仕組みによって描画されます。また、ページアダプターから作成されたテキストオブジェクトは、エディタのプレビューには表示されませんでした（矩形は表示されましたが、テキストは表示されませんでした）。

- [ ] **オンラインアイコン** — 部分的な表示：`view/marker.lua` は、`isUpdateAvailable(book)` の実行中にサムネイルの隅に赤いドットを表示します。これは「アップデートがあります」というバッジであり、オンラインまたはダウンロード済みを示すアイコンではありません。
- [x] **復元** — `restoreBtn` → `controller/command.lua` `CMD.restore` → `IAP.restorePurchases()` (iap_badger `iap.restore(false, …)`) を実行すると、サムネイルが更新されます。
- [x] **すべてを復元してダウンロード** — `restoreBtn`はタップするだけで購入履歴を復元します（ストアによる紐付け）。**長押し**すると`status.downloadAll()`が実行され、購入済みでまだデバイスに保存されていないすべてのブックを、一つずつ順番に取得します。ストアにはキューが存在しないため（`isDownloadQueue()`はスタブです）、ステートマシンを通じてユーザー自身のパスを再生するという回避策をとっています。

  ```lua
  local fsm = require("components.bookstore.smc.bookstoreFSM").getInstance()
  fsm.smc:clickImage(book)            -- ThumbnailDisplayed -> DisplayingDialog
  fsm.smc:startDownload(book, version) -- BookPurchased      -> NetworkMap.Downloading
  fsm.smc:backThumbnail()            -- Downloaded         -> ThumbnailDisplayed
  ```

`downloadManager.startDownload()` is never called directly: when it finishes, `onDownloadComplete` fires `onSuccess`, which exists only on `NetworkMap.Downloading`, and the store's `_default` raises `Undefined Transition` from any other state. Polling is on `fsm.smc:getState()` (the state belongs to the storeContext, not to the instance). Verified end to end against `BookServer`: `downloadable_bookFree.json 6` → `startDownload #downlodables 6` → `moveAsset` → `bookFree/copyright.txt` → the status line flips to `saved`. Three caveats from the same run: `NetworkMap.Downloading:Entry` calls `ctxt:startDownload()` with no book, so the console prints `Error smc:startDownload id is null` (harmless — the download was already started, but it is a plugin bug worth reporting); a book whose dialog cannot download (paid and unpurchased, or versioned where the version is picked in the dialog) stops the run instead of being forced; and the asset record such a download leaves behind has no sizes, which makes the book read as `update` for ever until `status.reconcile(book)` fills them in from the fetched copy in the sandbox's `tmp/` (see [TODO](#todo), *download all*).

- [x] **ブックのテーブルビュー** — サンプル内の `App/bookTOC/table.lua`（`table` ページ、`index.lua` に記載）および `components/table/page/statusTable.lua` に実装されています。1つのブックにつき1行で、4つのステータスが列として表示されます — `Name / Free? / Purchased? / Downloadable? / Downloaded? / Update?` — これらは `status.booleans(book)` から取得され、`< Library`、`Restore` (→ `IAP.restorePurchases()`)、および `Download all` (→ `status.downloadAll()`) が含まれます。ライブラリページのステータスラインをタップするか、`env.page = "table"` から開始することで開くことができます。すべてのセルはテキストオブジェクトではなく、**画像**です。文字はあらかじめ `App/bookTOC/assets/images/table/<key>.png|@2x|@4x` としてレンダリングされ、各画像の幅に合わせて `display.newImageRect` として配置されます。これは意図的な仕様です。ページコンポーネントから作成された `display.newText()` は、正しい文字列、位置、アルファ値を持っていてもエディタのプレビューには描画されませんが、画像は描画されます（ストアが独自のサムネイルを描画する仕組みと同様です）。インベントリがまだ更新されていないセルには `?` が表示されます（iap_badger にインベントリがない場合、`status.booleans` は `purchased` に対して `nil` を返します）。なお、これはページ自体の仕様ではなく、シミュレータの表示上の注意点です。ストックエディタのスキンは 960x590 で、`scale = "adaptive"` がウィンドウ全体を埋めるため、すべてのページの上下で 25 px が切り取られます。ライブラリのステータスラインとその `Restore` プレートはこの位置に配置されています。サンプルには、代わりに 960x640 のスキンが同梱されています（これは 480x320 のページをスケール 2 にしたものと正確に一致します）：

  ```bash
  kwik script run --script Scripts/editor_skin.py editor_skin
  ```

インストールされている2つのKwikスキンにも誤ったラベルが付いています。`kwikEditorLandscape`では590x960と宣言されていますが、実際には960x590の*横向き*ウィンドウとして開きます（`build.settings`が`landscapeRight`を要求するため、Solar2Dが回転処理を行います）。一方、`kwikEditorLandscape960x590`では960x590と宣言されていますが、実際には590x960の*縦向き*ウィンドウとして開き、ページがクリップされてしまいます。レイアウト自体は[Components]({{% relref "components.md" %}}#tablepsd--designed-not-in-the-project)にある`table.psd`のモックアップであり、実行中のアプリでは各要素が以下の凡例とともに表示されます：

  <img src="{{< ref-img "./img/kwik5-table-elements.png" >}}" width="900" class="popup-image">
- [x] **スクロールビュー** — `App/bookstoreScroll.lua` は*既存のオブジェクトのリスト*をスクロールします。親要素の変更や名前の変更は行われないため、ストアは引き続き自身のレイヤー（`sceneGroup.bookFreeIcon`）を見つけることができ、すべてのタップリスナーは設定されたオブジェクトに保持されます。指でページの `bg` レイヤーをドラッグするため、行やカバーの上で開始されたタップはそのままタップとして機能し、空白のページから開始されたドラッグはスクロールとして機能します。オフセットは両端でクランプ（固定）され、ウィンドウ外の行はマスクではなく可視性の設定によって非表示になります（エディタのプレビューにはステンシルがないためです）。テーブルの行はモデル（`ROW_FIRST + 30·n`）に基づいてレイアウトされるため、ブックの数に応じてリストが増加します。サンプルにある2冊のブックではオーバーフローは発生しませんが、一時的な8行のプローブによってその動作を確認済みです。このプラグインには `scroll` レイヤークラス（`components/kwik/layer_scroll.lua`）が付属していますが、これはエクスポート時の PSD グループからコンテンツを取得する `widget.newScrollView` であるため、実行時に作成された行をそこに入れることはできません。
- [ ] **ライブラリのポートレート表示** — 未実装です。サンプル版では意図的にスコープ外としており、ページは1920x1280のランドスケープ（横向き）のみとなります。
- [x] **ライブラリフィルター（すべて / ダウンロード済み / 未購入）** — サンプルでは: `Photoshop/bookTOC/libraryFilter/page.layers.yaml` → `libraryFilter.psd` → ライブラリの `filterBar`, `filterOn`, `filterAll`, `filterDownloaded`, `filterNotPurchased` レイヤーとなり、`App/bookstoreFilter.lua` がどのブックを表示するかを決定します。ストア側にフィルターを要求することはできません。ステートマシンは引数を保持していますが（`showThumbnail(filter)` → `createThumbnail(filter)` → `view/thumbnail.lua` の `create(filter)`）、そのビューは引数を読み取らず、またバイトコードであるためです。したがって、フィルターは `status.statusOf` を通じて、ページ自身のブックレイヤー（`<book>Icon`, `<book>Label`）に対して適用されます。これはステータスラインが使用しているものと同じ呼び出しです。`update` はダウンロード済みとしてカウントされ、`buy` が唯一の「未購入」状態です（`get` は購入済みですが、デバイスにはありません）。このモードはモジュール内に存在するため、ライブラリを離れて戻ってきた後も保持されます。サンプルの `docs/img/library-filter-{all,downloaded,notpurchased}.png` と、3つの状態を並べたものを参照してください：

  <img src="{{< ref-img "./img/kwik5-filter-states.png" >}}" width="700" class="popup-image">

これらのレイヤーの背後にあるPSDは、[Components]({{% relref "components.md" %}}#photoshop-files)に記載されているライブラリおよびダイアログファイルです。

### App/bookstore.lua

> `bookignored`（オプションのテーブル）を指定すると、Kwikエディタのブックテーブルから指定したブック名が非表示になります。このプロジェクトでは何も指定していません。`App/`にあるすべてのブックはサンプルの一部です。

モデルは `App/bookstore.lua` に存在します。プラグイン独自の `lua_modules/kwiksher/kwik/components/bookstore/` がコントローラー、ビュー、およびベースモデルを提供します。また、テンプレートに付属している `Solar2D/components/store/` は、それとは全く別のもの（bookstore ではなく、simple-unlock IAP glue）です。詳細は [Where the code lives]({{% relref "components.md" %}}#where-the-code-lives) を参照してください。`components/bookstore/index.lua` はプラグインのサンプル設定であり、必要に応じて URL、TOC、およびブックを共有モデルに書き込みます。そのため、これが**最初**にロードされ、その後にプロジェクトの値が設定されます。

```lua
local M = {}
--
require("components.bookstore.index") -- the plugin's example config, loaded first
local pageCommand = require("kwiksher.kwik").pageCommand
local model = require("kwiksher.kwik").model
--
model.debug = false
-- fetched as <URL><book>/assets.json at startup; it must stay a string with this
-- plugin version (a nil URL is concatenated by downloadManager.init)
model.URL = "http://localhost:8080/bookshop/"
----------
model.TOC = "bookTOC"
-- "" is the single-language lookup (env.lang is empty in this project)
model.LIBRARY_PAGES = { en = "components.library", [""] = "components.library" }
model.DIALOG_PAGES = { en = "components.dialog", [""] = "components.dialog" }
--
model.name = "catalog01"
--
model.books = {
  bookFree = {
    name = "bookFree",
    versions = {},
    titles = { en = "Book Free", [""] = "Book Free" },
    descriptions = { en = "The free book", [""] = "The free book" },
    isFree = true,
    isOnlineImg = true,
    isDownloadable = true,
    image = "App/bookFree/assets/images/page1/bg.png",
    productNames = { apple = "bookFree", google = "bookFree", amazon = "bookFree" }
  },
  bookOne = {
    name = "bookOne",
    versions = {},
    titles = { en = "Book One", [""] = "Book One" },
    descriptions = { en = "The paid book", [""] = "The paid book" },
    isFree = false,
    isOnlineImg = true,
    isDownloadable = true,
    image = "App/bookOne/assets/images/page1/bg.png",
    productNames = { apple = "bookOne", google = "bookOne", amazon = "bookOne" }
  }
}
--
model.purchaseAlertMessages = { en = "Your purchase was successful", [""] = "Your purchase was successful" }
model.restoreAlertMessages = { en = "Your items are being restored", [""] = "Your items are being restored" }
model.downloadErrorMessages = { en = "Check network alive to download the content", [""] = "Check network alive to download the content" }
model.descriptions = { en = "Kwik 5 bookstore sample", [""] = "Kwik 5 bookstore sample" }
model.titles = { en = "Library", [""] = "Library" }
--
model.gotoSceneEffect = "slideRight"
model.showOverlayEffect = "slideBottom"
--
M.new = function()
  return pageCommand.newBookstore(model)
end
--
M.model = model
--
return M
```

言語ごとに分かれたこのストアのバリアント（1つのブックにつき2言語、`libraryEn`/`libraryJP`、およびダイアログ内のバージョン選択機能）については、`kwik5-sample-bookstore-i18n`プロジェクトのドキュメントである[Book Versions]({{% relref "versions.md" %}})をご参照ください。

両方のブックにある `versions = {}` は「単一バージョン、言語バリエーションなし」を意味します。その後、ストアフロントはページのシーングループ内から `<book>Icon` と `<book>_<lang>` を検索します。`info`（ダイアログのテキスト）は、上記の `titles/descriptions` から取得され、モデルが `initPages()` 内の言語ごとに `model.info` へとコピーします。

ブックには `url`、`headers`、`auth`（そのブック自体のオリジンと、それを読むための資格情報）を持たせることもできます。そのため、有料のブックは必ずしもワールド・リーダブル（誰でも閲覧可能）である必要はありません。[A private bookshop]({{% relref "server.md" %}}#a-private-bookshop-per-book-origin-and-credentials) を参照してください。ここではどちらのフィールドも設定されていないため、このサンプルは以前と同様に `model.URL` からそのまま取得されます。


---
書店アプリには、複数の Kwik プロジェクト（ブック）が含まれています。各ブックの Lua ファイルはアプリのバイナリ内に埋め込まれていますが、画像や音声ファイルなどのアセットはバイナリには含まれず、ウェブサーバーからダウンロードする仕組みになっています。Apple の規制により、Solar2D ではインターネット経由で Lua ファイル（プログラムコード）を読み込むことができません。そのため、Lua ファイルはアプリのバイナリに埋め込む必要がありますが、その他のアセットについては HTTP サーバーからアプリへ転送することが可能です。

ライブラリのページでは、アプリ内課金によって読み込まれるブックを制御します。ユーザーがライブラリページのサムネイルビューでブックのアイコンをクリックすると、購入を希望する場合に購入ダイアログが表示されます。bookTOC(Table Of Content)というプロジェクトには、library.psdとdialog.psdが含まれています。

新しいブックを追加する場合は、まず `Solar2D/App/bookstore.lua` (`model.books`) にブックを追加する必要があります。TOCブック自体にはカタログファイルが含まれていないためです。

> ブックをいくつでも作成できますが、Bookstoreは数百冊ものブックを管理するようには設計されていません。

---
## サンプルファイル

このサンプルは、オリジナルの書店ドラフト（`base-proj`）から再構築された`kwik5-sample-bookstore`プロジェクトです。`kwik new`を使用して作成されたKwik 5プロジェクトであり、ドラフト内のブック、PSD、および`BookServer`がコピーされ、Kwik 5のページレイアウトに合わせて調整されています。

> **ドラフトからの変更点**
>
> | 下書き (Kwik 4時代) | 本プロジェクト (Kwik 5) | | --- | --- | | `App/<book>/components/<page>/index.lua` (シーンモデル) | `App/<book>/<page>.lua`; CLIとエディタはブックのルートにあるページを探します。`components.<page>.index`はランタイムのフォールバックとして残ります | | `App/bookTOC`には`index.lua`がありませんでした | `App/bookTOC/index.lua` = `{ "library", "dialog" }` | | `LIBRARY_PAGES = {en = "scenes.library"}` | `{ en = "components.library", [""] = "components.library" }` — `""`は単一言語のルックアップであり、`App.<TOC book>.components.<page>.index`は`showOverlay()`が構築するものです | | `components/bookstore/index.lua`は必要に応じて共有モデルを上書きします | `App/bookstore.lua`は**まず最初に**それを読み込み、その後にプロジェクトの値を書き込むため、プロジェクト側の設定が優先されます | | `config.lua` 320x480、サフィックス 1.5/3.0 | 480x320 横向き、サフィックス 2.0/4.0 — ページは1920x1280のPSDピクセルとして構成されます。つまり、スケール0.25の480x320のデザイン空間です |
>
> 各レイヤーファイルの `layerProps` は PSD のピクセルであり、`x`/`y` をレイヤーの**中心**としています。ランタイム実行時に 0.25 倍されるため、`components/<page>/layers/*.lua` の数値と PSD 内のレイヤー境界ボックスが正確に一致するようになっています。

```
  Photoshop
   ├── bookTOC
   │   ├── library.psd          the library page. layers: bg, rect3..rect12,
   │   │                        bookFreeIcon, bookOneIcon, bookOneLabel, restoreBtn,
   │   │                        purchaseBtn, savingTxt, savedBtn, downloadBtn
   │   └── dialog.psd           the purchase overlay. layers: bg, bookFreeIcon,
   │                            bookOneIcon, downloadBtn, hideOverlayBtn, infoTxt,
   │                            purchaseBtn, savedBtn, savingTxt (+ defaultIcon, unused)
   ├── bookFree
   │   ├── page1.psd  page2.psd  page4.psd  canvas.psd
   │   └── kwikconfig.json
   └── bookOne
       ├── page1.psd            bg, title, gotoBtn
       └── page2.psd            bg, gotoTOC, gotoTitle, gotoNextBook, gotoPreviousBook

  Solar2D
    ├── App
    │   ├── bookTOC
    │   │   ├── index.lua                  { "library", "dialog" }
    │   │   ├── library.lua  dialog.lua    page models (components.layers, page = { "bookstore" })
    │   │   ├── mediators/                 libraryMediator, dialogMediator, tableMediator
    │   │   ├── components/library/
    │   │   │   ├── layers/*.lua            one per PSD layer
    │   │   │   └── page/bookstore.lua      the page -> components.bookstore.index adapter
    │   │   ├── components/dialog/         same shape
    │   │   └── assets/images/{library,dialog}/<layer>.png|@2x|@4x
    │   ├── bookFree                       page1, page2, page4
    │   ├── bookOne                        page1, page2
    │   ├── bookstore.lua                  the model: books, TOC, library/dialog pages
    │   └── uiHandler.lua
    ├── config.lua                         480x320, scale adaptive, suffixes 2.0/4.0
    └── main.lua                           env.book = "bookTOC", env.page = "library"

  BookServer
    ├── bookshop/                          the packed assets.json + per-page zips (kwik bookserver pack)
    └── copyright.txt
```

`assets/images/<page>/<layer>.png`は、@1x/@2x/@4x（フルページのレイヤーの場合、480x320、960x640、1920x1280）で切り出されたPSDレイヤーです。ブックストアのボタンレイヤーは、`copyDisplayObject()`によってブックごとに再利用されるため、それぞれの矩形（rect）を持つ独立したレイヤーになっています。

BookServer
  - `kwik bookserver pack`が`Solar2D/App/<book>/assets/`を歩き、それぞれをジッパーで閉じます
    page folder into `BookServer/bookshop/<book>/`, writing `assets.json` (the zip's date and size)
    and `bg.png` (the online thumbnail) beside it, so the store can be exercised without the
    Simulator. The packer is the CLI's: `kwik bookserver pack bookFree bookOne`.

- node.jsを使用して、http-serverをインストールし、実行します

  ```
  cd BookServer
  http-server
  ```

Solar2D/App/bookstore.lua 内の http://localhost:8080/bookshop の URL を設定してください

  ``` lua
  -- App/bookstore.lua: load the plugin's example config first, then set the URL
  require("components.bookstore.index")
  local model = require("kwiksher.kwik").model
  --
  model.debug = false
  model.URL = "http://localhost:8080/bookshop/"
  ...
  ...
  ```

Solar2D

- シミュレーターで main.lua を開きます


---
## Solar2D

Solar2Dプロジェクトのルートディレクトリにはmain.luaがあります。

  ```
      ├─App
      │  ├─bookFree
      │  ├─bookOne
      │  ├─bookTOC
      │  ├─bookstore.lua
      │  └─uiHandler.lua
      ├─lua_modules
      │  └─kwiksher            the kwik 5 plugin: controller, components, commands

      build.settings
      config.lua
      main.lua
  ```

- main.lua

ブックとその最初のページは `env` における2つのフィールドです。ブートストラップ自体は、ファイルのさらに下にある `kwik.bootstrap(env.props)` によって行われます。

  ```lua
  env.book = "bookTOC"
  env.page = "library"
  ```

App/bookTOC/index.lua には各ページの名称がテーブルとして格納されており、`env.page` が開くページを指定します。

  ```lua
  local scenes = {
   "library",
   "dialog"
  }
  return scenes
  ```

- build.settings

アプリに権限を追加する必要がある場合があります。以下の権限はデフォルトの設定です。
  ```
      android  = {
        usesPermissions  = {
            "android.permission.INTERNET",
            "android.permission.WRITE_EXTERNAL_STORAGE",
            "com.android.vending.BILLING",
            },
      },

  ```

- config.lua

Androidデバイス用のGoogleライセンスキーを追加してください。

  ```
    license =
          {
              google =
              {
                  key = "Please set your google license key",
              },
          },
  ```

---
## ブックの目次

**library.psd** には、ブックのサムネイルと購入およびダウンロードのボタンが表示されます

<img src="{{< ref-img "./img/kwik5-library-psd.png" >}}" width="900" class="popup-image">

上記のコンポジットは `kwik5-sample-bookstore/Photoshop/bookTOC/library.psd` (1920x1280) です。レイヤー構成は、ページである `bg`、`rect3`…`rect12` (ライブラリのグリッドとボタンプレート)、`bookFreeIcon`、`bookOneIcon`、`bookOneLabel`、`restoreBtn`、`purchaseBtn`、`savingTxt`、`savedBtn`、`downloadBtn`、`statusTxt` (ステータスライン)、そして5つのフィルターレイヤー `filterBar`、`filterOn`、`filterAll`、`filterDownloaded`、`filterNotPurchased` となります。最後の5つのレイヤーは、独自のファイル `Photoshop/bookTOC/libraryFilter.psd` から構成されており、そのレイヤーリストは `Photoshop/bookTOC/libraryFilter/page.layers.yaml` です。

* 各 `{{bookName}}Icon`

これはプレースホルダーであり、続くレイヤーが各 `{{bookName}}Icon` の位置にコピーされます。

    * ダウンロード
    * 保存ボタン
    * テキストを保存中
    * 購入ボタン
* 復元ボタン

オンラインストア（Apple、Google、Amazon）で購入したブックの履歴を復元します。

> Kwik 5では、プレースホルダーは作成時に展開されます。そのため、PSDにはブックごとに1つのアイコンレイヤー（`bookFreeIcon`、`bookOneIcon`）が含まれており、それがランタイムが検索する名前（`sceneGroup[book.name .. "Icon"]`）となります。`copyDisplayObject()`は、コピーされた各ボタンを`icon + layer - content/2`に配置するため、ボタン自体の位置はアイコンからのオフセット値となります。

**dilaog.psd** には、ブックの画像、IAPボタン、および情報テキストが表示されています。

  <img src="{{< ref-img "./img/kwik5-dialog-psd.png" >}}" width="450" class="popup-image">

シミュレーターのライブラリページで `bookOneIcon` をタップすると、このページがオーバーレイとして開きます (`MainMap.DisplayingDialog` → `DialogMap.INIT` → `DialogMap.BookNotPurchased`)。ストア独自のスクリーンショット作成ヘルパーは、エディターのプレビュースケールでウィンドウをキャプチャするため、上記の図はキャプチャではなく PSD の合成画像です。

* ダウンロード
* 保存ボタン
* テキストを保存中
* 購入ボタン
* 情報テキスト
* overlayを非表示にするボタン

> `infoTxt`はテキストオブジェクトである必要があります。ダイアログは`infoTxt.text`を割り当てます。その他のレイヤーは画像です。

---
## ブック無料

無料のブック `Photoshop/bookFree/` には `page1.psd`、`page2.psd`、`page4.psd`、`canvas.psd` が含まれています。`App/bookFree/index.lua` は3つのページをリスト化しており、`App/bookFree/page<N>.lua` は各ページのモデルです。

- page1.psd — `bg`, `title`, `gotoBtn`

  <img src="{{< ref-img "./img/kwik5-bookfree-page1-psd.png" >}}" width="600" class="popup-image">

- page2.psd — `bg` および移動ボタン (`gotoTOC`, `gotoTitle`, `gotoPreviousBook`, `gotoNextBook`)

  <img src="{{< ref-img "./img/kwik5-bookfree-page2-psd.png" >}}" width="600" class="popup-image">

- 目次へ移動
- 1ページ目へ移動
- 次のブックへ

---
## bookOne

ストアでアンロックされる有料のブックについて：アートワークは `BookServer/bookshop/bookOne/` から配信されるため、パッカーがzip圧縮するのは `assets/images/page<N>/` のエントリとなります。

page1.psd — `bg`, `title`, `gotoBtn`

<img src="{{< ref-img "./img/kwik5-bookone-page1-psd.png" >}}" width="600" class="popup-image">

- page2.psd — `gotoTOC`, `gotoTitle`, `gotoNextBook`, `gotoPreviousBook`

  <img src="{{< ref-img "./img/kwik5-bookone-page2-psd.png" >}}" width="600" class="popup-image">

- 目次へ移動
- タイトルへ移動
- 前のブックへ移動

---
## BookServer
このスクリプトを使用して、画像と音声ファイルをzip形式で圧縮してください。

* `kwik bookserver pack`（旧 `compress_assets/main.lua`、Solar2D アプリ）

    ```lua

    command.setServerFolder("bookshop", "BookServer")

    local books = {
        {project = "bookFree", serverFolder = "bookFree"},
        {project = "bookOne", serverFolder = "bookOne"},
    }

    local onLineImages = {
        {project = "bookFree", serverFolder = "bookFree", image = "assets/images/page1/bg@4x.png"},
        {project = "bookOne", serverFolder = "bookOne", image = "assets/images/page1/bg@4x.png"},
    }
    ...
    ...
```

---
## TODO

現在のサンプルに含まれている内容（1つの言語については `kwik5-sample-bookstore`、バージョン管理されたストアについては `kwik5-sample-bookstore-i18n`）との比較です。「Done」項目には、作業の成果物がどこに格納されたかが記載されています。

- [x] **library.psd, dialog.psd** — いずれもサンプル（`Photoshop/bookTOC/`）に含まれており、ライブラリとダイアログのページを構成します。
- [x] **textLabels.psd, page_custscene.psd** — いずれもドラフトには存在しませんでした（ドラフトでは、ラベルはlibrary/dialog内の通常のレイヤーとして保持され、カットシーンのページはコードのみで構成されていたため）。そのため、これら両方のファイルは、Kwik-CLIを使用してYAMLのレイヤーリストからサンプル内にスキャフォールディング（雛形作成）され、使用されるようになりました。

  ```bash
  kwik script run create_layered_psd Photoshop/bookTOC/textLabels/page.layers.yaml \
                                  Photoshop/bookTOC/textLabels.psd
  ```

  * `Photoshop/bookTOC/textLabels.psd` — 文字をプレートとして：`labelRestore`,
    `labelDownloadAll`, `labelBack`, `labelBuy`, `labelDownload`, `labelSaved`, `labelLibrary`,
    `labelTable`, `nameBookFree`, `nameBookOne`, `loadingTxt`. Its layers are cut into
    `App/bookTOC/assets/images/textLabels/`, but only **two** of them are read at runtime:
    `nameBookFree` and `nameBookOne`, the cut scene's name plate (and the same two plates, copied
    into `assets/images/table/`, are the table's Name column). The `label*` plates are not drawn
    anywhere — each page rasterises its own words (`library.psd`'s `restoreBtn`, `table/restore.png`,
    `table/downloadAll.png`, `table/back.png`, `page_custscene/loadingTxt.png`) — so they are library
    art, not wiring:

    <img src="{{< ref-img "./img/kwik5-textlabels-plates.png" >}}" width="620" class="popup-image">

  * `Photoshop/bookTOC/page_custscene.psd` — `scrim` (ダークなフルページプレート)、`spinner`、`loadingTxt`。
    That is the new `cutscene` page (`App/bookTOC/cutscene.lua` + its component): it shows the scrim,
    the spinner and "Loading…", puts up the pending book's name from `textLabels.psd`, holds 900 ms,
    then opens the book. `App/bookstoreNav.lua` is the entry point —
    `nav.open("bookOne")` — and it dispatches the store's own switch event with
    `appName = bookName, gotoPage = "page1"` (without `gotoPage` the store asks the *current* app for
    a view named after the book and fails). Verified: table → name tap → `cutscene` → `page1.lua
    onInit` of `bookOne`.

    <img src="{{< ref-img "./img/kwik5-cutscene-elements.png" >}}" width="900" class="popup-image">

    Two things to know about that page as it stands. The `scrim` layer is drawn as a **solid-colour
    rect**, not as its PNG, and the `spinner` is a flat plate (colour `#2a3038`) that nothing rotates
    — the mock has no spinner art, so the page holds a square up. And `nameBookFree` /
    `nameBookOne` are dark on white, so on the near-black scrim they are drawn on a light chip; without
    it the book's name is invisible, which is how this page first shipped.

- [x] **restore.psd / showOverlay** — `restore` は `library.psd` (`restoreBtn`) のレイヤーであり、単独のファイルではありません。また、オーバーレイのパスが使用されています：`restoreBtn` → `IAP.restorePurchases()`、および購入ダイアログについては `app:showOverlay` → `components.dialog.index` となります。

  <img src="{{< ref-img "./img/kwik5-dialog-elements.png" >}}" width="900" class="popup-image">

- [x] **ライブラリフィルター**

  - [x] `All / Downloaded / NotPurchased` — 単一言語のサンプルおよびステートマシンで完了済み
    still builds an empty `filter` table (`smc/bookstoreFSM.lua`) and `view/thumbnail.lua`'s
    `create(filter)` still never reads it, so the filter is applied on top of the store instead of
    through it (see the bullet list above for what that means). What landed:
    `Photoshop/bookTOC/libraryFilter/page.layers.yaml` + `libraryFilter.psd` (built with
    `kwik script run create_layered_psd`), `Scripts/library_filter_layers.py` (cuts the PSD into
    `App/bookTOC/assets/images/library/filter*.png` at @1x/@2x/@4x and writes the five layer files),
    the five layers added to `App/bookTOC/library.lua`, and `App/bookstoreFilter.lua`. The i18n twin
    does not have it yet.

- [x] **build.settings — エディタテンプレートの除外** — 完了：`excludeFiles.all`が`lua_modules/kwiksher/resources/template/*`（およびアイコンと`.command`/`.bat`/`.vbs`のヘルパー）をリストアップしています。これはKwik 5における`editor.template/assets`の仕様です。

- [ ] **ライブラリページのポートレート表示** — 未実装であり、意図的にスコープ外としています。ページは1920×1280のランドスケープ（横向き）のみに対応しており、サンプル内のエディタウィンドウもそれに合わせて960×640となっています。

- [x] **復元**

  - [x] **すべてダウンロード** — `status.downloadAll()` 内の `Solar2D/App/bookstoreStatus.lua`: 長押しして
    `restoreBtn`, or the `Download all` cell of the table page, walks the books through the store's
    own transitions (`smc:clickImage` → `smc:startDownload` → `smc:backThumbnail`), one at a time.
    A download started that way leaves `Application Support/<book>_assets.json` with `date` but no
    `size`, and `downloadManager.isUpdateAvailable` compares both against the server's
    `assets.json`, so a book that was just fetched reads as `update` for ever — and `pending()` only
    lists books that are *not* downloaded, so "Download all" never revisits it.
    `status.reconcile(book)` fills the sizes in from the copy the download manager fetched into the
    sandbox's `tmp/`, and `statusOf` calls it once per book when it first sees that `update`; with
    it the run ends on `bookFree: saved`, without it on `bookFree: update`.
  - [x] **ステータス：復元済み（ダウンロード済み）のブック** — `status.booleans(book)` /
    `downloadManager.hasDownloaded` feed both the status line on the library and the table view.

- [x] **ライブラリ/テーブルページのスクロールビュー** — 完了：`App/bookstoreScroll.lua`、`components/table/page/statusTable.lua`に添付（行は`ROW_FIRST + 30·n`、ウィンドウ幅は90…300デザインpx、表示範囲でクリップ）および`components/library/page/bookstore.lua`（グリッドブロック。ページの設定では12個のセルがぴったり収まるようになっているため、ライブラリのオフセットは0で固定され、ブックが約7冊を超えるとテーブルのみがスクロールします）に添付。`scroll`はプラグインのレイヤークラスの一つですが、そのコンテンツはエクスポート時のPSDグループに依存しており、テーブルの行は実行時に構築されるため、ページモデルの変更ではなくコードによる実装としています。


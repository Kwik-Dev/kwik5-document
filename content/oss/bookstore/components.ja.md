---
title: "コンポーネント"
weight: 1
aliases:
  - "/advanced/bookstore/components/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 8283dd693de58514
translated_at: "2026-12-16"
---

bookstoreは以下のファイルとモジュールで構成されています




## Photoshopファイル

以下の図は、どちらも`kwik5-sample-bookstore/Photoshop/bookTOC/`のPSDを1920x1280で合成したものです。（`table.psd`は存在しません。ドラフトの`components/table`ページは、シーンもアートも含まれていない未完成のmaterialuiの実験用素材であり、サンプルには含まれていません。）

### library.psd

{{<img src="./img/kwik5-library-psd.png" width="600" class="popup-image">}}

### dialog.psd

{{<img src="./img/kwik5-dialog-psd.png" width="400" class="popup-image">}}

### table.psd — デザイン済み（プロジェクト内には含まれていません）

ライブラリは**テーブル**形式になっており、1つのブックにつき1行、4つのステータスが列として配置され、隅には `Restore` と `Download All` があります。これはステータス列と一括ダウンロードの設計思想に基づいており、このセットの中でファイルとして存在しない唯一の PSD です。

{{<img src="./img/kwik5-bookstore-table.png" width="800" class="popup-image">}}

* このキャプチャは、このページの前のリビジョンから残されたドラフトのモックアップです。`base-proj`には`Photoshop/bookTOC/table.psd`が存在せず（`library.psd`と`dialog.psd`のみ）、`kwik5-sample-bookstore`にも存在しないため、上記の2つの例のようにPSDからコンポジットをレンダリングすることはできません。
* そのドラフトのページ（`App/bookTOC/components/table/`、`mediators/tableMediator.lua`によって生成）は `index.lua` に記載されておらず、materialui（`Solar2D/extlib/materialui`、`components/mui`）で構築されていました。これらは Kwik 5 プロジェクトではないため、ページは引き継がれませんでした。Mediator は依然としてサンプルの `mediators/` に存在しているため、上記のツリーにはリストされています。
* 現在、サンプル内のページ（`App/bookTOC/table.lua`、`components/table/page/statusTable.lua`）では、セルがテキストオブジェクトではなく、あらかじめレンダリングされた**画像**（`App/bookTOC/assets/images/table/<key>.png|@2x|@4x`）として描画されています。正しい文字列と位置で`dynamictext`のセルを作成しても、エディタのプレビューには描画されません。これはi18nサンプルにおいて`i18n-2`として記録されている問題です。値は`status.booleans(book)`から取得されます。店舗の在庫が更新されていないブックには`?`が表示されます。

---
## Solar2D コンポーネント

- アプリ/ブックの目次

  ```
  ├── App
  │   ├── bookFree
  │   ├── bookOne
  │   ├── bookTOC
  |        ├── index.lua             ⭐️ { "library", "dialog" } — the scene list
  |        ├── library.lua           ⭐️ page model (components.layers, page = { "bookstore" })
  |        ├── dialog.lua            ⭐️ page model
  |        ├── table.lua             ⭐️ the table view (page = { "statusTable" })
  |        ├── cutscene.lua          ⭐️ the open-a-book screen (page = { "cutscene" })
  |        ├── mediators
  |        |      ├── libraryMediator.lua
  |        |      ├── dialogMediator.lua
  |        |      └── tableMediator.lua
  |        ├── assets
  |        |      ├── images/library/<layer>.png|@2x|@4x
  |        |      └── images/dialog/<layer>.png|@2x|@4x
  |        ├── components
  |        |      ├── library
  |        |      |      ├── layers
  |        |      |      |      ├── bg.lua
  |        |      |      |      ├── rect3.lua … rect12.lua
  |        |      |      |      ├── bookFreeIcon.lua
  |        |      |      |      ├── bookOneIcon.lua
  |        |      |      |      ├── bookOneLabel.lua
  |        |      |      |      ├── downloadBtn.lua
  |        |      |      |      ├── purchaseBtn.lua
  |        |      |      |      ├── restoreBtn.lua
  |        |      |      |      ├── savedBtn.lua
  |        |      |      |      └── savingTxt.lua
  |        |      |      └── page
  |        |      |            └── bookstore.lua ⭐️
  |        |      └── dialog
  |        |             ├── layers
  |        |             |      ├── bg.lua
  |        |             |      ├── bookFreeIcon.lua
  |        |             |      ├── bookOneIcon.lua
  |        |             |      ├── downloadBtn.lua
  |        |             |      ├── hideOverlayBtn.lua
  |        |             |      ├── infoTxt.lua
  |        |             |      ├── purchaseBtn.lua
  |        |             |      ├── savedBtn.lua
  |        |             |      └── savingTxt.lua
  |        |             └── page
  |        |                   └── bookstore.lua ⭐️
  │        └── (main.lua from the draft is replaced by Solar2D/main.lua)
  │
  ├── App/bookstore.lua               ⭐️ the store's model: books, TOC, library/dialog pages
  ├── App/bookstoreStatus.lua          ⭐️ statusOf / statusLine / booleans / pending / downloadAll / reconcile
  ├── App/bookstoreNav.lua             ⭐️ nav.open(book) — cut scene, then the switch event
  ├── App/bookstoreFilter.lua          ⭐️ the library's All / Downloaded / Not purchased filter
  ├── App/bookstoreScroll.lua          ⭐️ the scroll view the library and table pages use
  └── App/uiHandler.lua
  ```

`page/bookstore.lua`とKwik 5時代の綴りである`pages/bookstore.lua`のどちらも機能します。ページモデル内のクラス名がフォルダを選択します（`page = { "bookstore" }` → `components/<page>/page/bookstore.lua`、`pages = { "bookstore" }` → `components/<page>/pages/bookstore.lua`）。サンプルにはドラフトの`page/`が含まれています。

現在、モデルは `App/bookstore.lua` に格納されています。プラグイン独自の `lua_modules/kwiksher/kwik/components/bookstore/` には、コントローラー、ビュー、smc、およびベースモデルが含まれており、`App/bookstore.lua` がそれらを補完します。`components.bookstore.index` を使用する場合、そのファイルのサンプル設定が共有モデルに書き込まれるため、**最初に**ロードしてから値を設定してください。

---
### コードの保管場所

4つのパス、2人のオーナー。これらが混同されることが、ブックストアのプロジェクトが「何も動作しない」際によくある原因です。

| パス | オーナー | 概要 |
| --- | --- | --- |
| `Solar2D/lua_modules/kwiksher/kwik/components/bookstore/` | **plugin** — `kwik new` / `kwik install` によってインストールされ、`kwik update` によって全面的に置き換えられました。Lua 5.1 バイナリ形式で提供されます。 | エンジン：`index.lua`（設定例および`new()`）、`controller/`（`pageCommand`、`command`、`IAP`、`downloadManager`）、`model/base.lua`（デフォルト設定：`backgroundImg = "bg.png"`、`bookShelfType`、およびアラートメッセージ）、`smc/`（ステートマシン）、`view/`（ライブラリのサムネイル、ダイアログ）。プラグインが`package.path`に独自の`components/`ツリーを配置するため、`require("components.bookstore.index")`はこれらにアクセスします。 |
| `Solar2D/App/bookstore.lua` | プロジェクト | コードではなくデータです：`model.books`, `TOC`, `LIBRARY_PAGES`, `DIALOG_PAGES`, `URL`。これには**まず最初に**プラグインの`index`が必要になります。そのファイルが共有モデルに独自のサンプル設定を書き込み、その後にプロジェクトの値を設定するため、このファイルが最後に書き込みを行います。 |
| `Solar2D/App/<TOC book>/components/<page>/page/bookstore.lua` | プロジェクト | ページアダプターです。ページモデル内の `page = { "bookstore" }` により、ランタイムはこのファイルを必須とします。また、`init` / `create` / `didShow` / `destroy` を `components.bookstore.index` へ転送します。 |
| `Solar2D/components/store/` | **project** — テンプレートに同梱されており、ストアには関係ありません | これはブックストアではありません。これは、シンプルなアンロック機能を実現するためのIAPグルーです。`model.lua`（プロダクトカタログ）、`IAP.lua`（`iap_badger`ラッパー。デバイスビルド用に`salt`/`debug`を編集します）、そして`view.lua`（アラートとブロッキングスピナー）で構成されています。ページロック（プラグインの`controller/scene.lua`の最上部にあるガード。その`components/kwik/page_unlock.lua`モジュールはプラグインのソースツリーの一部です）および、Buy Product / Restoreコマンドは、`components.store.IAP`としてここに到達します。ブックストアはプラグインの`controller/IAP.lua`内に独自の購入パスを持っているため、このフォルダは使用されないままとなりますが、そのままにしておいてください。コストはかかりませんし、ページロックを使用するプロジェクトにはこれが必要だからです。 |

このプロジェクトには `Solar2D/components/bookstore/` は**含まれていません**。ドラフト版の kwik4 レイアウトでは、プロジェクト自体にコピーが保持されていました。しかし Kwik 5 では、エンジンはプラグインに属しており、プロジェクトは上記のモデルとアダプターのみを保持する仕組みになっています。

bookstore コンポーネントは、ページの components テーブルで定義されています。これにより bookstore.lua が呼び出されます。

- App/bookTOC/library.lua

  ```lua
    local sceneName = ...
    --
    local scene = require('controller.scene').new(sceneName, {
        name = "library",
        components = {
          layers = {
              {  bg ={ } },
              {  filterBar ={ } },
              {  filterOn ={ } },
              {  filterAll ={ } },
              {  filterDownloaded ={ } },
              {  filterNotPurchased ={ } },
              {  rect3 ={ } }, … {  rect12 ={ } },
              {  bookFreeIcon ={ } },
              {  bookOneIcon ={ } },
              {  bookOneLabel ={ } },
              {  restoreBtn ={ } },
              {  purchaseBtn ={ } },
              {  savingTxt ={ } },
              {  savedBtn ={ } },
              {  downloadBtn ={ } },
              ...
          },
          audios = {  },
          groups = {  },
          timers = {  },
          variables = {  },
          page = { "bookstore" }
        },
        commands = {  },
        onInit = function(scene) print("onInit") end
    })
    --
    return scene
  ```

- App/bookTOC/components/library/page/**bookstore.lua**


  ```lua
  local _M = {}

  local bookstore = require("components.bookstore.index").new()
  --
  function _M:init(UI)
  end
  --
  function _M:create(UI)
    -- the layer objects are indexed on UI.sceneGroup, not on UI.scene.view
    bookstore:init(UI.sceneGroup, UI.props)
  end
  --
  function _M:didShow(UI)
    bookstore:setSceneGroup(UI.sceneGroup)
  end
  --
  --
  function _M:destroy(UI)
    bookstore:destroy()
  end
  --
  return _M
  ```
アダプターは **components.bookstore.index**（プラグインのエンジン）を呼び出し、読み取るモデルの値は **App/bookstore.lua** から取得されます。
---
### モデル

- [x] in `App/bookstore.lua` （以前は `components/bookstore/model.lua` でした）

このプラグインの `lua_modules/kwiksher/kwik/components/bookstore/model/base.lua` はストアが読み取るベースであり、`App/bookstore.lua` がその内容を補完します。ファイル全体は [Bookstore](../) ページの *App/bookstore.lua* にあります。ここで重要なのは、ページをストアへと変換する役割を持つ、以下の2行のページ名です。

```lua
require("components.bookstore.index") -- the plugin's example config, loaded first
local model = require("kwiksher.kwik").model
--
model.TOC = "bookTOC"
model.LIBRARY_PAGES = { en = "components.library", [""] = "components.library" }
model.DIALOG_PAGES = { en = "components.dialog", [""] = "components.dialog" }
```

`components.library` / `components.dialog` はファイルパスではなくモジュールパスです。ストアはTOCアプリに対して `components.<page>.index`（このプロジェクトでは、ブックのルートにある `<page>.lua` ページモデルである `App/bookTOC/components/<page>/index.lua`）を要求します。ここでは `env.lang` が空であるため、`""` キーを使用して単一言語の検索を行います。

  - デバッグ

    if true, IAPBadger is in debug mode.

  - URL

    if book assets are downloadable, please set the server url

  - ライブラリのページ

    bookstore shows one of library page with lang value

  - ダイアログページ

    bookstore shows one of dialog with lang value

  - 名前

    the name for IAP catalog. You may create another model.lua with a different name

  - ブック

    - 名前

    - バージョン

      you can put language codes for multilingual books.

> バージョン用に新しい言語コードを独自に作成しても構いません。
      For example, instead of language code, use blue, red, green of colors as version

    - タイトル

    - 説明

    - 無料版

      true or false

    - isOnlineImg

      if **true**, the thumbnail is fetched from the server:
      `URL .. name .. version .. "/" .. (backgroundImg or image)` — see
      `view/thumbnailUtil.lua` (`if book.isOnlineImg then CMD:setButtonImage(...)`) and
      `downloadManager.setButtonImage`. This sample sets it true for both books.

      if **false**, the thumbnail stays the embedded layer image already in the App folder, and
      `image` is only the path recorded for it.

    - 画像

      thumbnail image path

    - 製品名

      if debug is false, productNames should be replaced with values of Apple store, Google play, Amazon store

---
### 表示

ストアのデザインはページそのものです。ライブラリのサムネイルやボタンはPSDのレイヤーとして扱われ、`components/bookstore/view/*`はそれらをコピー、配置、切り替えするだけです。

このライブラリは、プラグインのコードからではなく、ページのレイヤーからステータス**ライン**を表示します。ページが `statusTxt` (`dynamictext`) を保持しており、`App/bookstoreStatus.lua` がそれを埋めます — `statusLine()` → `"bookFree: saved bookOne: buy"` です。レイヤーはページ自身のレイヤー機構によって描画されるため表示されますが、ページアダプターから作成された `display.newText()` はエディタのプレビューに表示されません。そのため、このラインはページ内に存在しています。

`components/bookstore/view/thumbnailUtil.lua` — `refreshButton()` is what a reader sees as "status": the saved, purchase and download plates are shown or hidden per book (`savedBtn` alpha 1 when the book is on the device, `purchaseBtn` alpha 0 when it is not for sale). The sample does not add a status label of its own; it ships `Solar2D/App/bookstoreStatus.lua` for a project that wants one:

```lua
local status = require("App.bookstoreStatus")
status.init(model, lang)                 -- once, from the library page adapter
print(status.statusLine())               -- "bookFree: saved   bookOne: buy"
print(#status.pending())                 -- books paid for but not downloaded yet
status.downloadAll(function() … end)     -- long tap on restoreBtn: fetch them one at a time
```

`downloadManager.startDownload()` だけではマシンが `ThumbnailDisplayed` の状態になり、`onSuccess` ハンドラーが `Undefined Transition` を発生させてしまうため、`downloadAll()` はストア独自のトランザクション（`smc:clickImage(book)` → `smc:startDownload(book, version)` → `smc:backThumbnail()`）に従ってブックを処理します。

`isUpdateAvailable(book)`の実行中にサムネイルの隅に表示される赤い「update available」のドット（`components/bookstore/view/marker.lua`）です。これはプラグインが描画する唯一のバッジであり、オンライン/ダウンロード済みを示すアイコンはありません。また、このサンプルに含まれるPSDにはマーカーレイヤーは含まれていません（実行時に描画されます）。

アセットのzipファイルをダウンロードしている間の購入ダイアログ内のプログレスライン（`components/bookstore/view/spinner.lua` — `obj:updateText()`）について。ドラフトに含まれていた、マーカーとテキストの2枚の2020年のスクリーンショットは、このページから削除されました。それらの画像は、このサンプルには含まれていないレイヤー（赤いドットと `left min:sec` ラベル）を持つ kwik4 アプリを表示していたためです。

- components/bookstore/view/marker.lua

  ```lua
  local M = {}
  --
  function M.new (dst, group)
      print(dst, group)
      if dst.updateMark == nil then
          local obj = display.newCircle(0,0,4)
          obj.x = dst.x + dst.width/2
          obj.y = dst.y - dst.height/2
          obj:setFillColor(1,0,0)
          group:insert(obj)
          dst.updateMark = obj
      else
          dst.updateMark.alpha = 1
      end
  end
  ---
  return M
  ```
- components/bookstore/view/spinner.lua

```lua
local M = {}
--
function M.new (host)
    local obj = {}
    local spinner
    obj.host = host
    --
    function obj:show(host)
        if not spinner then
            spinner = display.newGroup()
            local hostName = host or obj.host or ""
            --Place a progress spinner on screen and tell the user the app is contating the store
            local spinnerBackground = display.newRect(0,0,360,600)
            spinnerBackground:setFillColor(1,1,1,0.75)
            --Spinner consumes all taps so the user cannot tap the purchase button twice
            spinnerBackground:addEventListener("tap", function() return true end)
            local spinnerText = display.newText("Contacting " .. hostName .. "...", 0, -20, native.systemFont, 18)
            spinnerText:setFillColor(0,0,0)
            --Add a little spinning rectangle
            local spinnerRect = display.newRect(0, 0,35,35)
            spinnerRect:setFillColor(0, 0)
            spinnerRect:setStrokeColor(1,1,1)
            spinnerRect.strokeWidth = 2
            transition.to(spinnerRect, { time=4000, rotation=360, iterations=999999, transition=easing.inOutQuad})
            --Create a group and add all these objects to it
            spinner:insert(spinnerBackground)
            spinner:insert(spinnerText)
            spinner:insert(spinnerRect)
            spinner.x, spinner.y = _W/2, _H/2
            spinner.spinnerText = spinnerText
        end
    end
```

* テキストを更新
    * startTime: ブックのダウンロード開始時刻
    * サイズ：進行中のサイズ
    * bookSize:ブックの全アセットの合計サイズ

    ```lua
    function obj:updateText()
        local percent = self.size/self.bookSize
        local sec     = os.difftime( os.time(), self.startTime)
        local remain  = math.floor(sec * (1.0/percent))
        local time    = os.date("*t", remain)
        self.spinnerText.text = math.floor(percent*100).." % (" ..self.size .."/" ..self.bookSize .." Mb) \n left " ..time.min..":"..time.sec
    end
    ```



---

### コントローラー

これらの関数は、ページやブックのナビゲーションに使用できます。イベントアクションとして設定することが可能です。

- components/bookstore/controller/pageCommand.lua - gotoTOC() - showView(page, options) - gotoSceneBook(book, page, version) - gotoSceneNextBook(version) - gotoScenePreviousBook(version) - gotoScene(event, version)
    - event = {target = {selectedPurchase= "bookOne"}}


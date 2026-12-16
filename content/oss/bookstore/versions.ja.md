---
title: ブックのバージョン
weight: 8
aliases:
  - "/advanced/bookstore/versions/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: e58369c481ac27b9
translated_at: "2026-12-16"
---

ブックは**2つ以上の言語バージョン**として販売できます。読者は一度の支払いで、希望する言語のアセットをダウンロードできます。ストアフロントにはブックと言語ごとに1つのサムネイルが表示され、購入ダイアログでバージョンを選択する仕組みです。

`kwik5-sample-bookstore-i18n`は、[Bookstore](../)で紹介されているストアのバージョン違いの兄弟プロジェクトです。同じ本屋、同じ本を、英語**と**日本語の両方で提供しています。このプロジェクトも、比較可能性を保つために、同じ手順（`kwik new`、次にドラフトの`Photoshop/bookshop_I18n`ソース）で独自のプロジェクトとして構築されています。`kwik5-sample-bookstore`では、本ごとに1つのライブラリページ、1つのダイアログ、1つのアプリという構成でしたが、こちらでは言語ごとにページ（`libraryEn.psd` / `libraryJP.psd`、`dialogEn.psd` / `dialogJP.psd`）が用意されており、さらに本と言語の組み合わせごとにアプリ（`book01en`、`book01jp`、`book02en`、`book02jp`）が用意されています。

  * book01en, book01jp — 「Book 01」、無料 * book02en, book02jp — 「Book 02」、有料

---
## ステップ・バイ・ステップ

空のフォルダからバージョン管理されたストアを作成するまでの10ステップです。各ステップの名称は、その下のセクションでファイルの詳細を表示する項目に対応しています。

1. **プロジェクトを作成します。** `kwik new kwik5-sample-bookstore-i18n`（テンプレート）を作成した後、`kwik install`を実行して`Solar2D/lua_modules/kwiksher/`をCLIのプラグインと一致させます。これは単一言語のサンプルの一部ではなく、独自のプロジェクトです。2つのライブラリページ、2つのダイアログ、そして4つのbookアプリが含まれています。
2. **ブックと使用言語を決定してください。** ここでは、`book01`（無料）と`book02`（有料）があり、それぞれ英語と日本語に対応しています。つまり、ブックアプリは`book01en`、`book01jp`、`book02en`、`book02jp`の4つで、目次ページの言語が2種類となります。言語はアプリ内の設定ではなく、*ブックアプリの名前*の一部として扱われます。`book01en`と`book01jp`は、カバー画像は共通していますが、それぞれ別のブックです。
3. **ページを描画します。** `Photoshop/bookTOC/`には言語ごとに1つのPSD（`libraryEn.psd`、`libraryJP.psd`、`dialogEn.psd`、`dialogJP.psd`）を、`Photoshop/book01en/page1.psd`には…ブックアプリごとに1つのフォルダを用意します。ストアが検索する必要があるすべてのレイヤーには、そのブックの名前と言語（`book01_en`、`book01_jp`、`book02_en`、`book02_jp`）が付けられ、さらにマーカーが上に描画する「New」バッジ用の`book01_en_Banner`も用意してください。
4. **エクスポートと確認**。各PSD（またはレイヤーリストとして作成されたページの場合は `kwik script run create_layered_psd`）に対してUXPエクスポートを実行します。`kwik layer list --book bookTOC` で確認してください。`libraryEn` に `book01_en`、`book01_jp` ... がリストされていること、そして `kwik book list` に5冊のブックと4ページのTOCが表示されていることを確認してください。
5. **モデルの入力** `Solar2D/App/bookstore.lua` を実行するには、**まず** `components.bookstore.index` が必要です（共有モデルに独自のサンプル設定を書き込みます）。その後、`model.TOC = "bookTOC"`（言語ごとのルックアップテーブル）と、ブックアプリごとに1つの `model.books` エントリを設定します。

   ```lua
   model.LIBRARY_PAGES = { en = "components.libraryEn", jp = "components.libraryJP" }
   model.DIALOG_PAGES  = { en = "components.dialogEn",  jp = "components.dialogJP"  }
   model.books = {
     book01en = { name = "book01en", versions = {}, isFree = true, isDownloadable = true,
                  isOnlineImg = true, image = "App/book01en/assets/images/page1/bg.png",
                  titles = { en = "Book 01", jp = "Book 01" },
                  descriptions = { en = "…", jp = "…" },
                  productNames = { apple = "…book01en", google = "…book01en", amazon = "…book01en" } },
     -- book01jp, book02en, book02jp the same shape
   }
   ```

キーは言語コード（`en`、`jp`）であり、`""`ではありません。単一言語のサンプルにおける`""`キーが存在するのは、そのプロジェクトの`env.lang`が空であるためです。
6. アプリをそのうちの1つに向けてください。`Solar2D/main.lua`: `env.book = "bookTOC"`, `env.page = "libraryEn"`, `env.lang = "en"`. `env.mode == "development"`で`env.props.scale = 2`と`httpServer = true`を設定します。各ページは1920×1280 PSDピクセルとして構成されるため、スケールを1に設定すると、ページ全体がエディタウィンドウの中央に半分のサイズで描画されます。これは空白のページとして表示されるため、このプロジェクトにおいて最も混乱を招く箇所となります。
7. **各言語にページアダプターを割り当てます。** ページモデルがモジュール名を指定します。`page = { "bookstore" }`は`components/libraryEn/page/bookstore.lua`を意味します。2つの言語には2つのアダプターがありますが、これらが渡す`lang`以外の仕様は同一です。
8. **ブックショップをパックします。** `kwik bookserver pack book01en book01jp book02en book02jp`（すべてのアプリには `assets/` フォルダが含まれます）を作成し、次に `python3 -m http.server 8080 --directory BookServer` で配信します。`model.URL` は `/bookshop/` で終わる必要があり、zip 内のすべてのアーカイブは、ランタイムがアセットを `Application Support/<book>/` に移動できるように、そのページ（`bg.png` ではなく `page1/bg.png`）をルートにする必要があります。
9. **実行してみましょう。** `kwik run` → `libraryEn` では、ブックと言語ごとに1つのサムネイルが表示されます。サムネイルをタップすると購入ダイアログが開き、バージョンを選択できます。`env.lang = "jp"` をタップすると、目次が `libraryJP`（`復元` / `購入` / `ダウンロード`）に切り替わります。
10. **出荷前に必ず確認してください。** `kwik book list`, `kwik asset check bookTOC` (および各ブック)
    `kwik run` with no Lua error, one download through the dialog, and `curl -s
    http://localhost:8080/bookshop/book01en/assets.json`.

---
## シミュレーター内での操作

上記のページはPSDのコンポジットです。これらは、以下の条件（`kwik run`、開発モード、960×640のエディタウィンドウ）で実行されているものと同じ画面です。

英語ライブラリ — `env.lang = "en"`、ブック**および**言語ごとに1つのサムネイル：

{{<img src="./img/kwik5-i18n-library-en-running.png" width="900" class="popup-image">}}

日本語のライブラリ — `env.lang = "jp"`; 図版は `libraryJP.psd` (`復元`, `購入`, `ダウンロード`, `取得中…`, `保存済`) に由来します：

{{<img src="./img/kwik5-i18n-library-jp-running.png" width="900" class="popup-image">}}

購入ダイアログ（英語および日本語）— `Purchase` と、バージョンリスト（`English` / `Japanese`）。同一のページモジュールが両方を描画し、プレートセットによって言語が決定されます。

{{<img src="./img/kwik5-i18n-dialog-en-running.png" width="450" class="popup-image">}} {{<img src="./img/kwik5-i18n-dialog-jp-running.png" width="450" class="popup-image">}}

独自のブックアプリとして — `book01en`, `page1` (このサンプルのプレースホルダーページ):

{{<img src="./img/kwik5-i18n-book01en-page1.png" width="900" class="popup-image">}}

---
## このサンプルにはまだ含まれていません

動作はしますが、[single-language sample](../)と比較して、あえて機能が完全には揃っていない状態にしています。不足しているのは、もう一方のプロジェクトが備えている以下のような「つなぎ」の機能すべてです。

| 機能 | 何が不足していますか？ |
| --- | --- |
| **ライブラリのステータスライン** | `libraryEn.psd` / `libraryJP.psd` には `statusTxt` レイヤーが存在しないため、`App/bookstoreStatus.lua` に含まれる `bookstoreStatus.statusLine()` を埋めるための要素がありません。 |
| **`booleans()`, `downloadAll()`, `reconcile()`** | `bookstoreStatus.lua`には含まれていません。ダウンロードは購入ダイアログからのみ行われます。「購入済みのすべてを取得」という機能はなく、ダウンロード後に残るアセットレコードの修復も行われません（レコードは永続的に`update`と読み取られ、`pending()`によってスキップされます）。 |
| **テーブルビュー** | `table.lua` ページモデルなし、`components/table/*` アダプターなし、`assets/images/table/*` プレートなし。 |
| カットシーン | `cutscene.lua`、`components/cutscene/*`、`page_custscene.psd`はもちろん、`App/bookstoreNav.lua`もありません。そのため、ブックはストア独自の`changeThisMug`パスによってのみ開かれ、スイッチに必要な`gotoPage`は含まれていません。 |
| **ライブラリフィルター** | 「すべて / ダウンロード済み / 未購入」の機能は実装されていません。どちらのライブラリの PSD にもフィルターバーがなく、`App/bookstoreFilter.lua` も存在しません。ストア独自の `filter` 引数は引き継がれていますが、一度も読み込まれていません。 |
| **スクロールビュー** | `App/bookstoreScroll.lua`がない場合、4枚のカバーがあればグリッドがぴったり収まり、スクロールが発生することはありません。 |
| **エディタウィンドウ** | no `Scripts/editor_skin.py` なので、選択されている Kwik skin で開かれます。なお、インストールされている両方の Kwik skin はラベルが誤っています（[Simulator]({{% relref "simulator.md" %}}) を参照してください）。 |
| プレートのツール設定 | `Scripts/cut_plates.py`（@1x/@2x/@4xで`assets/images/<page>/`に分割されたPSDビルド）および`Scripts/library_filter_layers.py`は含まれません。 |
| **アーキテクチャに関する注記** | no `docs/BOOKSTORE.md` — ストアのどちら半分がプロジェクトのソースで、どちらがプラグインのバイトコードであるかを示すページです。`ISSUES.md` では、代わりに欠陥をカバーします。 |

同じリストがプロジェクトの `README.md` の上部にもあるため、マニュアルを開かなくても、リポジトリを開いた人なら誰でも確認できます。

---
## Photoshop

```
Photoshop
 ├── bookTOC
 │   ├── libraryEn.psd    bg, dummy, book01_en, book01_jp, book02_en, book02_jp,
 │   ├── libraryJP.psd    book01_en_Banner … book02_jp_Banner, restoreBtn,
 │   │                    purchaseBtn, savingTxt, savedBtn, downloadBtn
 │   ├── dialogEn.psd     bg, book01_en/_jp, book02_en/_jp, version buttons,
 │   └── dialogJP.psd     purchaseBtn, savedBtn, savingTxt, downloadBtn,
 │                        infoTxt, hideOverlayBtn
 ├── book01en  page1.psd  page2.psd        bg, title, gotoBtn
 ├── book01jp  page1.psd  page2.psd        (+ page2: gotoTOC, gotoTitle,
 ├── book02en  page1.psd  page2.psd            gotoNextBook, gotoPreviousBook)
 └── book02jp  page1.psd  page2.psd
```

英語ライブラリ — 言語ごとにブックのサムネイルを1つ表示（`book01_en`、`book01_jp`、**New** バッジ付き）。使用されるプレートはすべて共通の `restoreBtn` / `purchaseBtn` / `savedBtn` / `savingTxt` / `downloadBtn` です。

{{<img src="./img/kwik5-i18n-library-en.png" width="900" class="popup-image">}}

日本語ライブラリ — `env.lang = "jp"`（`復元` = 復元、`購入` = 購入、`ダウンロード` = ダウンロード、`取得中…` = ダウンロード中、`保存済` = 保存済み）の同一ページ:

{{<img src="./img/kwik5-i18n-library-jp.png" width="900" class="popup-image">}}

購入ダイアログ（英語および日本語）— バージョンリスト（`英語` / `日本語`）は、ライブラリ内の2つのサムネイルのリンク先です：

{{<img src="./img/kwik5-i18n-dialog-en.png" width="450" class="popup-image">}} {{<img src="./img/kwik5-i18n-dialog-jp.png" width="450" class="popup-image">}}

---
## Solar2D

ページモデルに変更はありません。変更されるのは、各言語が指定するページモジュールと、各ブックがバージョンを宣言する点のみです。

- `Solar2D/main.lua` — 英語版のライブラリから開始し、`en`をストアの言語として設定します

  ```lua
  env.book = "bookTOC"
  env.page = "libraryEn"
  env.lang = "en"
  ```

- `Solar2D/App/bookTOC/index.lua` — 言語ページごとに1シーン

  ```lua
  local scenes = {
    "libraryEn",
    "libraryJP",
    "dialogEn",
    "dialogJP",
  }
  return scenes
  ```

- `Solar2D/App/bookstore.lua` — 各ブックに `versions`、言語ごとに1ページずつのモジュール

  ```lua
  model.TOC = "bookTOC"
  model.LIBRARY_PAGES = { en = "components.libraryEn", jp = "components.libraryJP", [""] = "components.libraryEn" }
  model.DIALOG_PAGES  = { en = "components.dialogEn",  jp = "components.dialogJP",  [""] = "components.dialogEn" }

  model.books = {
    book01 = {
      name = "book01",
      versions = { "en", "jp" },
      titles = { en = "Book 01", jp = "ブック 01", [""] = "Book 01" },
      descriptions = { en = "The free book", jp = "無料の本", [""] = "The free book" },
      isFree = true,
      isOnlineImg = true,
      isDownloadable = true,
      image = "App/book01en/assets/images/page1/bg.png",
      productNames = { apple = "book01", google = "book01", amazon = "book01" },
    },
    -- book02 the same, isFree = false
  }
  ```

`versions`を設定すると、ストアは`<book>Icon`ではなく`sceneGroup[<book>_<lang>]`（その上の`book01_en`個のレイヤー）を参照し、`<URL><book><lang>/assets.json` — `bookshop/book01en/`をリクエストします。

---
## BookServer

言語はストアが取得するURLの一部となるため、ブックと言語ごとにフォルダを作成する必要があります。kwik-CLIがパックを行い、生成されたzipファイルがストアによって取得されます。

```lua
command.setServerFolder("bookshop", "BookServer")

local books = {
    {project = "book01en", serverFolder = "book01en"},
    {project = "book01jp", serverFolder = "book01jp"},
    {project = "book02en", serverFolder = "book02en"},
    {project = "book02jp", serverFolder = "book02jp"},
}

local onLineImages = {
  {project = "book01en", serverFolder = "book01en", image = "assets/images/page1/bg@4x.png"},
  {project = "book01jp", serverFolder = "book01jp", image = "assets/images/page1/bg@4x.png"},
  {project = "book02en", serverFolder = "book02en", image = "assets/images/page1/bg@4x.png"},
  {project = "book02jp", serverFolder = "book02jp", image = "assets/images/page1/bg@4x.png"},
}
```

`command.setOnlineImage(...)`は、ブックの`page1/bg@4x.png`を、ストアフロントが要求するサムネイルである`bookshop/<serverFolder>/bg.png`にコピーする機能です。これは、このプロジェクトの`main.lua`で有効になっています（出荷されたドラフトでは、ループがコメントアウトされていました）。

Simulatorを使用せずに、CLIでそのツリーを書き出します：

```bash
kwik bookserver pack book01en book01jp book02en book02jp
python3 -m http.server 8080 --directory BookServer
curl -s http://localhost:8080/bookshop/book01en/assets.json
```

  - bookshop/book01en/assets.json, `images/page1.zip`, `page2.zip`, `audios/*.zip`, `bg.png` - bookshop/book01jp/, bookshop/book02en/, bookshop/book02jp/ — 同一の形状

---
## 認証済み

```bash
kwik book list                 # bookTOC: libraryEn, libraryJP, dialogEn, dialogJP
                               # book01en/book01jp/book02en/book02jp: page1, page2
kwik asset check bookTOC       # ok, model.lua is consistent with the code and the files
kwik run                       # libraryEn, bookstore init, MainMap.ThumbnailDisplayed
kwik interact send book02_en   # MainMap.DisplayingDialog → the version dialog
```

:8080 で `BookServer` が配信されている間、実行ログには失敗したリクエストや Lua エラーは表示されていません。

---
## ユースケース・メモ

* サムネイルから直接ブックを開くことはできません。アイコンをタップするとダイアログが開き、そこでバージョンを選択してください。
* 購入が完了すると、読者はそのバージョンのダウンロードボタンをクリックして、Bookサーバーから該当する言語のアセットzipを取得します。
* `kwik5-sample-bookstore` (単一言語のサンプル) はライブラリ内に1つの `purchaseBtn` を保持しますが、このようなバージョン管理されたストアでは、代わりにダイアログのバージョンボタンを使用します。

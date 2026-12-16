---
title: ナビゲーションサムネイル
weight: 110
summary: "ページサムネイルのナビゲーションストリップを設定します。画像の保存場所、配置方法（水平または垂直）、特定のページを除外する方法、および表示・非表示の切り替え方法について説明します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 66f159f0b25a8cb2
translated_at: "2026-12-16"
---

ブックのナビゲーションストリップは、ページサムネイルのスクロールビューです。これは `custom/components/thumbnailNavigation.lua`（`Solar2D/main.lua` に記載されている一般的なコンポーネント）によって構築され、`custom/components/page_navigation.lua` 内にストリップを描画します。このページでは、セットアップ、配置、および描画される画像について説明します。ストリップの表示と非表示の操作については、[Show/Hide Navigation]({{% relref "/kwik_editor/actions/Page/show_hide_navigation" %}}) を参照してください。

## 独自のブックでセットアップしてください

`kwik5-sample-actions` **`Page`** ブックは実例として作成されています。4つのシーン（`page`, `page01`, `page02`, `page03`）と、ページフレームの下端にあるストリップ、そしてアクションごとに1つのトリガーで構成されています。その配線を以下の順序でコピーしてください。

**1. 2つのコンポーネントが存在している必要があります。** これらはプロジェクトテンプレートに同梱されています。これらより前に作成されたプロジェクトの場合は、`Kwik-Dev/kwik5-project-template` からコピーできます（注意：`kwik update` は `Solar2D/lua_modules` のみを更新し、`Solar2D/custom/` は更新しません）。

```
Solar2D/custom/components/thumbnailNavigation.lua   -- per-book style + the opener
Solar2D/custom/components/page_navigation.lua       -- the strip; show()/hide()/isVisible
```

`Solar2D/main.lua` は最初の要素を共通コンポーネントとして登録するため、すべてのページでそれがビルドされます。

```lua
kwik.setCustomModule("custom", {
  commands = { "myEvent" },
  components = { "myComponent", "thumbnailNavigation", "index" },
})
```

**2. ストリップにはファイルではなく、ブックのシーンがリストされます。** 例えば、`UI.props.scenes`（つまり`Solar2D/App/<book>/index.lua`）のように表示されます。サンプルでは以下の通りです：

```lua
-- Solar2D/App/Page/index.lua
local scenes = { "page", "page01", "page02", "page03" }
return scenes
```

通常の手順でページを追加してください。そのままストリップが自動的に読み込みます。

```bash
kwik page add Page page04 --no-layer
```

**3. すべてのシーンにサムネイルを設定する**（詳細は下記の [読み込み対象ファイル](#which-files-it-reads) を参照してください）。サンプルでは `Scripts/nav_thumbnails.py` が作成したプレースホルダーを使用していますが、本番環境ではエクスポート機能を使用します。

```bash
kwik exporter publish --thumbnails     # App/<book>/assets/thumbnails/<psd name>.png
```

**4. 表示/非表示のアクションとトリガーを追加します。** アクションはPageカタログに用意されています。トリガーは、タップ操作を伝達するクラスを持つレイヤーです。

```bash
kwik command add showHideNavigation --book Page --pages page \
  --actions '[{"command":"page.showHideNavigation","params":{"mode":""}}]'

kwik layer add navToggle --book Page --pages page \
  --shape new_text --size 120x40 --x 360 --y 700 --class button \
  --action onTap=showHideNavigation
```

`mode`は`""`（トグル）、`"show"`、または`"hide"`です。サイズは**コンテンツのピクセル数**に基づいています。そこでのページフレームは480×320（1920×1280のデザインフレームを4で割った値）であるため、サンプル内のボタンはページサイズではなく120×40となっています。

**5. タップして開きます。** `thumbnailNavigation` によって作成される小さな三角形がオープナーとなります。その角の形状は設定可能です（詳細は以下の `openButton` を参照してください）。タップ操作を行わない場合（ターミナルでの利用などに便利です）でも、プラグインのインタラクション・エンドポイントは同じパスを実行します。

```bash
kwik interact send navToggle --book Page --page page   # needs env.props.httpServer = true
```

**6. 全体の確認**。サンプルでは、シーンリスト、サムネイル、ストリップ自体のアルファ値による表示/非表示、実際のボタンレイヤーのタップ、autoPlay、`page03`および`reload`の動作を検証しています。

```bash
cd ~/GitHub/kwik5-sample-actions
./Scripts/verify-nav.sh          # [navcheck] lines + RESULT PASS/FAIL
```

### ページをめくるように、一ページずつ

4枚のスクリーンショットはすべてエディターモードのものです。ストリップは**緑色のページフレーム**（ステージの長方形）の内側、その下端に配置されています。通常、ページが表示されているときは自動的に隠れますが、ここではページの内容の横にストリップを表示させるために、開いた状態にしています。

`page`はコントロールページです。`NAV`でストリップの表示/非表示を切り替え、`NEXT`でブックを`page02`までスクロール、`RELOAD`で現在のページをリロード、`AUTO`で自動ページめくりを開始できます。ストリップには4つのシーンすべてが表示され、現在表示中のシーンは暗く表示されます。

{{<img src="./img/navigation-page.png" width="600" class="popup-image">}}

`page01`–`page03`はナビゲーションのターゲットです。各ページごとのカラープレート、右上にある`BACK` (`gotoPage` PREVIOUS)、そして現在のページが暗くなった状態の同じストリップで構成されます。

{{<img src="./img/navigation-page01.png" width="600" class="popup-image">}}

{{<img src="./img/navigation-page02.png" width="600" class="popup-image">}}

{{<img src="./img/navigation-page03.png" width="600" class="popup-image">}}

フレームの右下にある青い三角形がオープナーです。その角が、以下に示す`openButton`の設定に対応しています。

## 水平か垂直か、そしてその配置場所

`direction`は**ステージの長方形**の端を選択し、その端に沿ってストリップを配置します。

| `direction` | ストリップ実行 | 厚さ |
|---|---|---|
| `"top"` (デフォルト) | 水平方向、上端 | `thumbnailHeight/4 + 2×spacer` |
| `"bottom"` | 水平方向、下端 | 同じ |
| `"left"` | 垂直方向、左端 | `thumbnailWidth/4 + 2×spacer` |
| `"right"` | 垂直方向、右端 | 同じ |

`spacer`は`page_navigation.lua`の内側に10 pxあります。ステージの矩形は以下の通りです：

- **エディターモード** — エディターが緑色のガイドとして描画するページフレーム（`(contentWidth-480)/2, (contentHeight-320)/2`, 480×320）です。ボックスのデザイン座標はこのフレーム内にマッピングされます。そのため、ストリップはレイアウトしているページの中に配置される形になります。
- **editor off** — ガイドが表示されないため、長方形の部分がセーフエリアとなります。書き出されたアプリでは、ストリップが画面の端にぴったりと収まります。

ブックごとの配置設定は `custom/components/thumbnailNavigation.lua` に保存されます：

```lua
local navigationProps = {
  -- the sample: bottom edge, bigger tiles, opener tucked into the frame's bottom-right
  Page = {
    direction      = "bottom",
    thumbnailWidth  = 1920/5,   -- drawn at /4 → 96 px wide
    thumbnailHeight = 1280/5,   -- drawn at /4 → 64 px tall
    openButton = { anchor = "bottomRight", margin = 28, size = 22 },
  },

  -- a vertical strip down the right edge
  Catalogue = {
    direction      = "right",
    thumbnailWidth  = 1920/10,
    thumbnailHeight = 1280/10,
    openButton = { anchor = "bottomLeft" },   -- keep it clear of the strip
  },
}
```

`direction` はブックに対して固定されています。ストリップ内で水平と垂直を混在させることはできません。変更を適用するにはページをリロードするだけで済み、ページファイル自体が書き換えられることはありません。

> オープナーは、ストリップとは反対側に配置してください（下部のストリップの場合は `bottomRight`、右側のストリップの場合は `bottomLeft`）。そうしないと、ストリップが開いている間に、三角形がサムネイルの下に隠れてしまいます。

## ページを無視する

`exclude`はシーン名を指定します。除外されたシーンはストリップには**描画されません**。そのシーンは`index.lua`に残ったままロードされ、`gotoPage`から引き続きアクセスすることが可能です。

```lua
local navigationProps = {
  Page = {
    direction = "bottom",
    exclude   = { "page02" },        -- page02 exists but has no tile
  },
}
```

名前は`App/<book>/index.lua`のエントリであり、ページやフォルダのパス、またはレイヤー名ではありません。詳細は以下の2点です：

- **現在の**ページは常にリストに表示されますが、グレーアウトされ、タップすることはできません。`exclude` は、表示させる必要のないページ（表紙、クレジット、隠しブランチなど）に使用します。
- すべてのシーンを除外すると、空のストリップが残ります。ブックからストリップを完全に削除するには、代わりに `navigationProps[book] = false` を使用してください。

## 読み込み対象のファイル

```
Solar2D/App/<book>/assets/thumbnails/<scene>.png
```

- 1つの**シーン**につき1つのファイルを使用します。ここでいうシーンとは、ページフォルダやレイヤーではなく、`Solar2D/App/<book>/index.lua` のエントリの名前を指します。
- `app.props.thumbDir .. scene .. ".png"`として読み込まれ、`thumbDir = "App/<book>/assets/thumbnails/"`（`kwik/controller/index.lua`）を使用しています。
- ストリップは各エントリーを `thumbnailWidth / 4` × `thumbnailHeight / 4` で描画します。デフォルト設定（`1920/10` および `1280/10`）では **48×32** となり、ソースの PNG はフルページ（1920×1280）であることが想定されています。Solar2D がダウンスケーリングを行うため、別途小さなサイズを生成する必要はありません。
- ファイルが存在しないシーンは、シーン名の**テキストラベル**として描画されます。これはページ名を変更した際に発生する現象です。ストリップ自体は機能しますが、見た目が絵本ではなくなってしまいます。

同じフォルダには `bookCollection.lua` (`App/<book>/assets/thumbnails/<book.image>`) で使用されているショップカバーも含まれているため、フォルダごと削除しないでください。

## 制作方法

**Photoshop exporter** を使用して公開する場合：

```bash
kwik exporter publish --thumbnails       # every selection the panel holds
kwik exporter export p1 p2 --thumbnails  # just these pages
```

`export.selections{thumbnails=true}`を使用すると、パネルが各PSDを開き、ドキュメントのフルサイズで`App/<book>/assets/thumbnails/<psd name>.png`として`doc.saveAs.png`します（リサイズ処理の呼び出しは意図的にコメントアウトされています。スケーリングは実行時に行われます）。名前はPSDのファイル名となるため、**PSDは必ずシーンと同じ名前にする必要があります**。その後、名前を変更する機能はなく、`index.lua`との照合も行われません。

これは、PSDに埋め込まれたサムネイルまたは `psd_thumbnails.py` (`<page>/thumbnail.jpg`) から生成される **Photoshop Files** リストのプレビューとは異なるものです。`--thumbnails` はそれらに一切干渉しません。

Photoshopがなくても、レイアウト作業中にプレースホルダーを生成できます。サンプルの `Scripts/nav_thumbnails.py` を使用すると、シーンごとにラベル付きのプレートが作成されます。

## オプション

`custom/components/thumbnailNavigation.lua`はブックごとに1つのスタイルを保持しており、App名によってブックごとに上書きすることが可能です。

```lua
local navigationProps = {
  -- myBook = false,                              -- no strip at all
  -- myBook = { direction = "bottom", exclude = {"page1"} },
}
```

| キー | 意味 |
|---|---|
| `direction` | `top`、`bottom`（水平）または`left`、`right`（垂直）— ストリップがステージの長方形のどの辺に配置されるかを示します。デフォルトは`top`です。 |
| `exclude` | スプライトシートに含めないシーン名 |
| `alpha` | ストリップの背景の不透明度（`0` = サムネイルのみ） |
| `backColor` | 背景色, `{r, g, b}` |
| `thumbnailWidth` / `thumbnailHeight` | ジオメトリを削除します。各サムネイルは `/4` で描画されます。 |
| `openButton` | ストリップを開く三角形は `{ anchor = "topLeft"\|"topRight"\|"bottomLeft"\|"bottomRight", margin = 28, size = 22 }`、またはコンテンツ座標における明示的な `x`/`y` です。デフォルトは `topLeft`、`10,10` です。エディターモードではエディターのレイヤーパネルの下に配置されているため、サンプルでは `bottomRight` となっています。 |

不明なブックにはデフォルト設定（上部のストリップ、48×32タイル、左上から開始）が適用されます。設定を無効にするには、ブック内で `false` を設定してください。スタイルはブックごとに一度だけ解決されてキャッシュされるため、`navigationProps` を変更した場合はシミュレーターの再起動が必要です。

## 確認中

`kwik5-sample-actions` は、コントロールページにある `Page` book を起動し、すべてのシーンのサムネイルが正常に解決されていることを含め、機能全体が正しく動作していることを検証します。

```bash
cd ~/GitHub/kwik5-sample-actions
./Scripts/verify-nav.sh          # [navcheck] lines + RESULT PASS/FAIL
```

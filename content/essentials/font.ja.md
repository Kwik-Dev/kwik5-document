---
title: フォント
weight: 111
summary: "Kwik bookでのカスタムフォント：RobotoおよびNoto Sans JP。kwik fontを使用してピン留めされたファイルを読み込み、日本語フォントのオプションを利用します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5df68b320ec0ce6f
translated_at: "2026-12-16"
---


[native.getFontNames().](https://docs.coronalabs.com/api/library/native/getFontNames.html) を使用して、利用可能なデバイスのフォント名を確認します。

[カスタムフォント](https://docs.coronalabs.com/guide/system/customFont/index.html) TrueType (.ttf) および OpenType (.otf) フォントが理論上サポートされています


**Roboto** フォントファイルは、**Google Fonts** から直接ダウンロードできます。これはこのフォントの公式かつ最も信頼できるソースです。Apache License v2.0 に基づくフリーフォントであるため、商用・個人用プロジェクトのどちらでも問題なく使用できます。

### フォントの入手方法と使用方法

1.  **フォントをダウンロードする**: [Google FontsのRobotoのページ](https://fonts.google.com/specimen/Roboto)にアクセスします。右上にある**「Download family」**ボタンをクリックしてください。これにより、すべてのフォントウェイトとスタイル（Thin、Light、Regular、Medium、Boldなど）が含まれた`.zip`ファイルが、`.ttf`または`.otf`形式でダウンロードされます。
2.  **ファイルを解凍する**: ダウンロードしたファイルを解凍してください。個別のフォントファイル（例：`Roboto-Regular.ttf`、`Roboto-Bold.ttf`など）が含まれたフォルダが展開されます。
3.  **Solar2D プロジェクトへの追加**: 使用する特定の `.ttf` または `.otf` フォントファイルを、Solar2D プロジェクトのディレクトリにコピーしてください。専用の `fonts` サブフォルダを作成してそこに配置することをお勧めします。
4.  **コード内での参照**: `main.lua` やその他のコードファイル内で、フォントをファイル名で参照できるようになりました。例：
    ```lua
    local myText = display.newText( "Hello World!", 100, 100, "Roboto-Regular.ttf", 24 )
    ```
5.  **テスト**: Solar2D シミュレーターでプロジェクトを実行します。プロジェクトの一部としてカスタムフォントファイルを使用しているため、シミュレーター上およびすべてのデバイスで正しくレンダリングされ、プラットフォームを問わず一貫したルック＆フィールを実現できます。


> AppleのSan Franciscoフォントのライセンス契約は非常に厳格です。このフォントは、Appleのオペレーティングシステム（iOS、macOSなど）上で動作するソフトウェア製品のユーザーインターフェースを作成する目的のみに使用できると定められています。

----

## `kwik font`を使用してフォントを取得しています

このCLIは従来の `Scripts/fetch_google_fonts.sh` に代わるものです。以前のスクリプトが使用していた2つの `google/fonts` ベースURLは現在404エラーを返しますが、このCLIは、スクリプトと全く同じ名前で同じファイルを配信しているソースを特定し、それぞれを検証します。

```bash
kwik font                        # the pinned catalog: name, sha256, source (offline)
kwik font fetch                  # all seven files
kwik font fetch --font Roboto-Regular --font NotoSansJP-Regular
kwik font fetch --dry-run        # say what would be written, and where
```

カタログには、スクリプトが取得したのと同じ7つのファイルが含まれています。

| ファミリー | ファイル |
|---|---|
| Roboto (Apache-2.0) | `Roboto-Regular.ttf`, `Roboto-Bold.ttf`, `Roboto-Italic.ttf`, `Roboto-Medium.ttf` |
| Noto Sans JP (SIL OFL) | `NotoSansJP-Regular.ttf`, `NotoSansJP-Bold.ttf`, `NotoSansJP-Medium.ttf` |

- すべてのダウンロードは `sha256` と照合されます。すでに一致するファイルがある場合は `skipped` と報告されるため、2回目を実行しても何も変更されず、(`--force` の再ダウンロードも行われません)。
- ブックが解決された場合はデフォルトのターゲットは `Solar2D/App/<book>/assets/fonts` となり、それ以外（旧スクリプトの場所）の場合は `Solar2D/fonts` となります。`--target <dir>` を使用すると、この設定を上書きできます。
- `list`（デフォルト）は、プロジェクトやネットワークを必要としません。

フルフラグおよび終了コード: [`kwik font`]({{% relref "/kwik_CLI/utilities" %}}#kwik-font)

## 日本語フォント

日本語のフォントは、漢字、ひらがな、カタカナといった文字数の多さから、ラテン文字ベースのフォントよりもはるかに大きく、複雑です。

### 1. Font Squirrel
Font Squirrelには「Japanese」タグが付いたフォント専用のセクションがあります。そこでは**Soukou Mincho**などの無料の日本語フォントを見つけることができます。ただし、コレクションには限りがあり、サイト上のすべてのフォントが同じオープンソースライセンスで提供されているわけではないため、各フォントのライセンスを必ず事前に確認するようにしてください。

### 2. Bunny Fonts
Bunny Fontsは、オープンソースの日本語フォントを探すのに最適な選択肢です。Google Fontsのプロキシとして、**Noto Sans JP**や**Noto Serif JP**といった人気の日本語フォントファミリーが含まれています。これらは幅広いCJK（中国語、日本語、韓国語）文字をカバーするように設計されており、SIL Open Font Licenseの下でライセンスされているため、お客様のユースケースにも最適です。

### 3. Google Fonts（現在も最適な選択肢です）
代替案をご希望とのことですが、**Google Fonts**には、最も広範でメンテナンスの行き届いたオープンソースの日本語フォントコレクションがあることは特筆すべき点です。これらは細部まで丁寧に設計されており、文字セットのサポートも非常に充実しています。代表的なものは以下の通りです：

* **Noto Sans JP**: 清潔感のあるモダンなサンセリフ体フォントファミリーです。
* **Noto Serif JP**: Noto Sans JPと相性の良い、伝統的なセリフ体フォントファミリーです。
* **M Plus 1p**、**Kosugi Maru**、**Sawarabi Mincho**などの他のオプションもご利用いただけます。

### 日本語フォントに関するその他の優れたリソース：

* **無料の日本語フォント**: このサイトでは、商用利用可能なライセンスを持つものが多数含まれる、無料の日本語フォントを専門に扱っています。伝統的な明朝体やゴシック体から、よりユニークな手書き風のフォントまで、多彩なスタイルを見つけることができます。
* **Fontesk**: 様々なソースからフォントを集めたサイトで、一部のオープンソースの日本語フォントも含まれています。新しいフォントを見つけたり、使用前にライセンスを確認したりするのに適しています。

日本語フォントをダウンロードする際は、文字数が非常に多いため、Robotoのようなラテン系フォントに比べてファイルサイズが大幅に大きくなることに注意してください。これは正常な動作であり、アプリの最終的なファイルサイズを検討する際の考慮事項となります。

## Roboto

Solar2D アプリでは、Roboto をデフォルトとして推奨しています。Apache-2.0 ライセンスで、クリーンかつニュートラルな印象を与え、UI と絵本の両方の表現に対応可能です。**最小限のセット**に留めることで、APK/IPA のサイズを小さく保てます。ウェイト（太さ）の追加は、デザイン上必要な場合にのみ行うようにしてください。

### ⭐ おすすめの最小セット

1. **Roboto-Regular.ttf** — 本文用フォント：ストーリーの段落、ダイアログ、メニューラベル、一般的なUIに使用します。
2. **Roboto-Bold.ttf** — 見出し、ボタン、キャラクター名、強調テキストに使用。

ほとんどのアプリではこれで十分です。必要に応じて、**1つ**のサードパーティ製ファイルのみを追加してください。

- **Roboto-Italic.ttf** — 引用、ヒント、プレースホルダー、スタイル付きのナレーション
- **Roboto-Medium.ttf** — キッズ向けアプリや絵本のUIには、より親しみやすいこのフォントがおすすめです。Regularよりも太く、Boldほど強すぎないため、ラベルに安定感を与えつつも主張しすぎません。イタリック体は、小さな画面では読みやすさを損なう可能性があり、年少の読者にはあまり適していません。

Thin、Light、Black、Condensedはブランディング上の決定事項であり、デフォルトではありません。`kwik font fetch`は4つのRobotoファイルをすべて（`Regular`、`Bold`、`Italic`、`Medium`）インストールするため、3つ目のフォントを試す際に追加のダウンロードは発生せず、ディレクトリのエントリが消費されるだけです。

### 📁 フォルダー構造

```
project/
  fonts/
    Roboto-Regular.ttf
    Roboto-Bold.ttf
    Roboto-Medium.ttf     # or Roboto-Italic.ttf
```

プロジェクトのルートからの相対パス、またはフォント名で指定します（拡張子は省略可能です）：

```lua
local title = display.newText( "Hello World!", 100, 100, "fonts/Roboto-Bold", 24 )
local body  = display.newText( "Story text…",   100, 140, "fonts/Roboto-Regular.ttf", 18 )
```

パスはプロジェクトのルート（`Solar2D/`）からの相対パスです。`Solar2D/fonts/`にあるファイルは`"fonts/Roboto-Regular"`となります。一方、ブックの解決時に Kwik Exporter のデフォルトのターゲットとなる、ブック自身のフォルダ内に取得されたファイルは `"App/<book>/assets/fonts/Roboto-Regular"`となります。

## 例：biscuit-comes-home の `font` ページ

リファレンスプロジェクト内の `biscuit_design/font` では、デバイスのフォント、次にインストールされている3つのファイルという順で、同じ文章が4回設定されています。

- `native.systemFont` — バンドルされているものはありません。
- `fonts/Roboto-Regular` — Apache-2.0;
- `fonts/Roboto-Bold` — Apache-2.0;
- `fonts/NotoSansJP-Regular` — SIL OFL. テキストは「**ビスケットがいえにきた**」とし、11文字がボックス内に収まるよう、フォントサイズを一段階下げて設定してください。

{{<img src="./img/font-page.png" width="600" class="popup-image">}}

このページは手動で編集されたものではなく、自動生成されたものです。`Scripts/design_build.sh`には`kwik font fetch --target Solar2D/fonts --font Roboto-Regular --font Roboto-Bold --font NotoSansJP-Regular`を実行する`font`ステップがあり、その後、`kwik layer add … --class text`と`kwik layer set … font=fonts/Roboto-Regular`を使用して各行を書き込みます。何もチェックインされていない（`Solar2D/fonts/`はgitignoredされている）ため、新規にクローンした際にフェッチすることでページを取得できます。ブックのページスウィープでは、他のページと同様に、フレーミング PASS、エラー 0 として記録されています。

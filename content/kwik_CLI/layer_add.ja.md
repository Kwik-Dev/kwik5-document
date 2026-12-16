---
title: "レイヤーの追加"
chapter: true
weight: 7
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 9aca8c25245685b0
translated_at: "2026-12-16"
---

> **ステータス：実装済み。** `kwik layer list`、`add`、`set`、および `remove` は完了しています（`lua/commands/layer.lua`、`test/specs/layer/`）。その後のレイヤーのプロパティ編集については [Layer properties]({{% relref "/kwik_CLI/props" %}}) を、削除については [Removing things]({{% relref "/kwik_CLI/remove" %}}) をご覧ください。

`kwik layer add`は、[Books and pages]({{% relref "/kwik_CLI/book_page" %}})の作成時と同じレイヤー/クラスのセマンティクスを使用して、既存のページにレイヤーを追加します。動詞を指定せずに`kwik layer`を使用すると、シーンの順序に従ってページのレイヤーがリストアップされます。

```text
kwik layer [<book>] [flags]         list a page's layers
kwik layer add <layer> [flags]      add a layer (a shape by default) to pages

kwik layer add <layer> --book <book> --pages <pages>…
        [--shape new_rectangle|new_ellipse|new_text]     # default: new_rectangle
        [--image] [--type png|jpg]                       # image layer instead of a shape
        [--parent <parent>]                              # add a child under a nested parent
        [--size ss|s|m|l|ll|<WxH>]                       # default: m (½ of the short edge)
        [--x <n>] [--y <n>] [--rotation <deg>]           # default: tiled, rotation 0
        [--dummy-size ss|s|m|l|ll|<WxH>] [--dummy-color <name|#rrggbb>] [--no-dummy]
        [--class c1,c2]                                  # attach generated classes
        [--action key=value]                             # bind a class's M.actions entry
        [--layer <file>[@<class>,…]]                     # opt-in: import instead of generate
        [--replace <from>=<to>] [--no-replace]           # class-file substitution
        [--force] [--dry-run] [--json] [--project <path>]
```

ページ内に既に存在する名前のレイヤーを追加すると、`--force` の場合は例外として終了します。`--pages` が省略された場合、`add` はすべてのページがデフォルトとなります。

`--size`はレイヤーが作成される際のサイズであり、`--dummy-size`は`--image`レイヤーに書き込まれたプレースホルダー画像のサイズのみを指します。これらは同じプリセットを共有しています。

**`--parent <parent>`** は**ネストされた**レイヤーを追加します。子レイヤーはシーン内およびディスク上で親レイヤーの下に配置され、`parent/child` として指定されます。親レイヤーが既に存在している必要があります。詳細は [Nested layers]({{% relref "/kwik_CLI/nested_layers" %}}) を参照してください。

## 新規作成、またはエクスポートされたファイルのインポート

レイヤーが生成される方法は2通りあり、これらを混同しないように注意してください。**Kwik-CLI が自律的にエクスポート結果を読み取ることはありません。**

|  | **新規作成** — デフォルト | **エクスポートとインポート** — オプション設定 |
|---|---|---|
| 使い方 | `--layer`を使用せずに`kwik layer add <layer>`および`page add`を利用するには、プラグインの`bg.lua`を使用します。 | `kwik layer add <layer> --layer <file>[@<class>]`、または`page add --layer <file>` |
| Kwik-CLIの機能 | プラグイン独自のテンプレート（`shape/new_rectangle.lua`, `new_ellipse.lua`, `new_text.lua`, `new_image.lua`）をデフォルト設定でレンダリングし、レイヤーが画像の場合はダミー画像を生成します | ファイルをそのままコピーし、`--class`とその兄弟要素を`emitter_gemini.lua → <page>.json`の置換のみ適用してコピーします |
| その後のファイルの所有権は誰にあるのでしょうか？ | CLI：`layer set`は`_properties.lua`を所有し、`add --force`がそれを置き換えます | エクスポートされたファイルの1行目は `-- $weight=…` です。この部分は編集しないでください。**次にエクスポートを行うと、この行は上書きされます。** |

インポートパスが必要な理由は、エクスポートされたレイヤーがジオメトリ（PSDの境界、x/y座標、カラー、スプライトタイプなど）を保持しており、CLI側でそれらを自動生成することができないためです。これは**常に明示的なリクエスト**として扱われます。CLIは `components/<page>/layers/` をスキャンして取り込むファイルを探すことはありません。また、`--layer` 引数がエクスポート先を指し示さない限り、エクスポートされた出力ファイルを開くこともありません。

インポートされたファイルがエクスポートされたものである場合、`layer add` は、`--json` 内の `"source": "generated" | "exporter" | "file"` というパスを通ったことを示し、さらに対象のレイヤー名を記した `warn` 行を表示します。なお、`--layer` は `--image` または `--shape` と併用することはできません。


## 2種類のレイヤー

レイヤーは2種類の要素のいずれかを描画するため、CLIは作成または変更を行う前に、どちらであるかを把握しておく必要があります。これは、`layer add`、`layer set`、`layer remove`、`layer rename`のすべてが合意しておくべき規約です。

| 種類 | ランタイム | ピクセルアセットが必要ですか？ | ～から生成されました |
|---|---|---|---|
| **画像** | `components.kwik.layer_image` | **はい** — `assets/images/<page>/<layer>.png` (または `.jpg`)、オプションで `@2x`/`@4x` を使用 | `resources/template/components/pageX/shape/new_image.lua`, `layer/layer_image.lua` |
| **shape** (デフォルト) | `components.kwik.layer_shape` — `createRectangle` / `createCircle`、またはテキストには`display.newText`を使用してください | **いいえ** — ベクターとして描画されています | `shape/new_rectangle.lua`, `new_ellipse.lua`, `new_text.lua`, `layer/layer_shape.lua`, `layer_text.lua` |

ディスクリミネーターは、そのレイヤーファイルが元となったテンプレートであり、ファイル自体から確認できます。

- **image** — `kind = "pixel"`、`type = "png" | "jpg"`、`require("components.kwik.layer_image")`、および`imagePath = "<page>/<name>.<type>"`。`shapedWith`は含まれません。
- **shape / text** — `shapedWith = "new_rectangle" | "new_ellipse" | "new_text"`のみ対応し、`type`には対応していません。プラグインの`layer_shape.createRectangle` / `createCircle`によって生成されるか、あるいは`new_text.lua`が直接`display.newText`を呼び出します。

実際の例：`App/BTree_test/components/animation/layers/background.lua`は画像レイヤー（`kind = "pixel"`、`type = "png"`）であり、`App/animation/components/blink/layers/rect_0.lua`は`shapedWith = "new_rectangle"`です。

## デフォルトは図形です

**デフォルトでは、`kwik layer add`はシェイプを作成します。** シェイプはアセットを必要としないため、常に作成に成功し、目に見える編集可能なオブジェクトとして残ります。一方、イメージレイヤーはピクセルがなければ存在できません。

`--image`は代わりに画像のレイヤーを要求し、`--shape <new_rectangle|new_ellipse|new_text>`がそのシェイプを選択します。

## 画像レイヤーのアセット解像度

順序に従って：

1. **`<book>/assets/images/<page>/<layer>.png`、次に`.jpg`、そして`.jpeg`** — この順序でそのまま使用してください。`@2x` / `@4x` ファイルは、Solar2Dにおけるオプションのサフィックスです。サフィックス付きのファイル単体でも画像として扱われ、これらのファイルが変更されることはありません。
2. そうでない場合は、**ダミーを生成**します。これにより、レイヤーが即座にレンダリングされるため、後で同名の実際のファイルをドラッグ＆ドロップするだけで置き換えが可能になります。これは、フラグによってサイズと色が指定されたフラットな画像です。

| フラグ | 値 | デフォルト |
|---|---|---|
| `--dummy-size` | `ss` (固定の64 × 64)、`s` (キャンバスの1/4)、`m` (1/2)、`l` (3/4)、`ll` (キャンバス全体)、または明示的な`<WxH>` | `m` |
| `--dummy-color` | `magenta`, `gray`, `white`, `black`, `red`, `green`, `blue`, `yellow`, `cyan`, `#rrggbb` | `magenta` |
| `--type` | `png` \| `jpg` | `png` |

キャンバスは、レイヤーの `x`/`y`/`width`/`height` がすでに存在する Kwik/PSD の座標空間です。テンプレートのデフォルトの横向き設定（`build.settings` `orientation.default = "landscapeRight"`）では **1920 × 1280**、縦向きでは **1280 × 1920** となります。これは Solar2D の `config.lua` コンテンツサイズ（`320 × 480`）の4倍の大きさであり、`app.getPosition` の `x * 0.25` がマッピングされるサイズ、および `background` レイヤーテンプレートで `1920/4, 1280/4` としてハードコードされているサイズと一致します（このテンプレートは `kwik` に埋め込まれています: `kwik script which background`）。

各プリセットは、アスペクト比を維持したままキャンバスの一定割合のサイズになります。ただし、`ss`のみは固定された小さなスウォッチです（リファレンスの`rect_0` / `ellipse_0` はそれぞれ 62 × 59 および 67 × 67 であるため、キャンバスの割合で指定するとそれらよりも大幅に大きくなってしまいます）。表示されているランドスケープサイズ：

| プリセット | ベース | 1x (横向き) | `@2x` | `@4x` |
|---|---|---|---|---|
| `ss` | 修正済み | 64 × 64 | 128 × 128 | 256 × 256 |
| `s` | ¼ | 480 × 320 | 960 × 640 | 1920 × 1280 |
| `m` | ½ | 960 × 640 | 1920 × 1280 | 3840 × 2560 |
| `l` | ¾ | 1440 × 960 | 2880 × 1920 | 上限あり（長辺4096） |
| `ll` | 1 (キャンバス) | 1920 × 1280 | 3840 × 2560 | 上限あり（長辺4096） |

選択されたサイズは新しいレイヤーの `width`/`height` (デザインユニット) にも書き込まれるため、ダミーが引き伸ばされることはありません。また、`--dummy-size 800x600` はプリセットを上書きします。プリセットはあくまでショートカットであり、制約ではありません。まだ置き換えられていないダミーがすぐに見つけられるよう、デフォルトの色は `magenta` に設定されています。

ダミーは指定されたサイズに加え、**2倍および4倍のサイズ**でも、プロジェクトの `config.lua` が宣言する `imageSuffix`（`{["@2x"]=2.0, ["@4x"]=4.0}`）と一致するように `<layer>@2x.png` / `<layer>@4x.png` として書き出されるため、スケールが正確に保たれます。長辺が 4096 px を超える場合、`@4x` ファイルは上限値で書き出されます。これにより、見た目が全く同じ単色で出力され、`ll` ダミーが 7680 × 5120 のアロケーションになるのを防ぎます。

プレースホルダーを受け取るよりもエラーを知りたい呼び出し手に対しては、`--no-dummy` は代わりに拒否（exit 3）を返します。

シェイプにダミーは必要ありません。まず `m` のプリセットと `gray` の塗りで作成され、その後の形状の調整は `kwik layer set` が担当します。シェイプには同じプリセットが使用されるため、レイヤーの種類に関わらず、レイヤーのサイズは常に同じ意味を持ちます。

### A `path` クラスによって生成されたカーブが取得されます

ランタイムは `create` の時点で `path.filename` を読み取ります。ファイルが存在しない場合は `buildAnim` を返さずに終了します。そのため、エクスポーター独自のカーブが存在しない場合、`kwik layer add --class path` はレイヤーの周囲に4つのポイントを持つカーブである `<book>/assets/images/<page>/<layer>_Path_open.json` を書き込み、`path.filename` をそれで埋めます。

既存のファイルはそのまま保持され、`--dry-run` が両方のファイルを計画します。

## ページ上にタイル状に配置します

A generated layer is **centered in the next cell** of the largest grid of `<width> × <height>` cells that fits the canvas (2 × 2 for the default `m`), in scene order, so a page built one `layer add` at a time does not stack every layer on the center.

- `--force` でレイヤーを置き換えても、**そのスロットは維持されます**。
- グリッドが一杯になると、次のパスはわずかなステップで**カスケード（段階的にずらす）**されるため、2つのレイヤーが全く同じ位置に重なることはありません。
- `--x` / `--y` (および `--rotation`) は、作成時のタイル状の配置を上書きします。その後、特定の配置を行うのは `kwik layer set` の役割です。
- `--layer`をインポートすると、独自のジオメトリが適用され、両方の設定は無視されます。

> 出荷済みのファイルをコピーするのではなく、ダミーを生成するのは意図的な仕様です。これは、Kwik Plugin 自体の `resources/template/assets/images/pageX/bg.png` が 1000 × 520 であり、`@2x`/`@4x` は 1x とバイト単位で同一（そのためスケールが正しくありません）であること、また、レイヤーごとにサイズや色を指定できないためです。

ダミーは画像のないレイヤーに対してのみ書き込まれ、既存のアセットが上書きされることはありません。

これは `page add` のデフォルトのレイヤー（プラグインの `layer/bg.lua`）を変更するものではありません。このデフォルトレイヤーは、`shape/new_*` テンプレートではなく、プレーンな `newModule` レイヤーです。このセクションでは、`layer add` を使用して CLI 自体が作成するレイヤーについて説明します。

## 各動詞がコードとアセットにどのような操作を行うかの解説

| 動詞 | コード | アセット |
|---|---|---|
| `layer add` (shape, **default**) | `new_rectangle.lua`から`layers/<layer>.lua`を書き出し、シーンのエントリを追加します | 翻訳対象のテキストを入力してください。 |
| `layer add --image` | `new_image.lua`から`layers/<layer>.lua`を書き出し、シーンのエントリを追加します | `assets/images/` から解決するか、そうでなければダミーを生成します (`--dummy-size`, `--dummy-color`, `--type`) |
| `layer set` | プロパティのみ — `<layer>_properties.lua`、またはクラスファイル | 一度も触れたことがない |
| `layer rename` | レイヤーファイル、`_properties`/classの兄弟要素、およびシーンキーの名前を変更します | `<old>.png\|jpg`およびその`@2x`/`@4x`を`<new>…`に変更し、`imagePath`を書き換えてください。 |
| `layer remove` | 生成されたレイヤー、`_properties`、すべてのクラスファイル、およびシーンのエントリを削除します。 | デフォルトでは**保持**されます。アセットを共有したり、再生成にコストがかかったりする場合に便利です。`--images` を入力すると削除されます。 |

`layer set` は種類を変更しません。シェイプを画像に変換する（またはその逆を行う）場合は、エクスポート機能に属する「生成された」レイヤーファイルを置き換えることになります。したがって、それは `set` ではなく、`layer remove` + `layer add --image`、あるいは将来の `--kind` となります。

## クラス

`--class c1,c2`は新しいレイヤーにクラスを付加します。各`<name>_<c>.lua`は、プラグインの`<group>/defaults/<c>.lua`とクラステンプレートから**生成**されます。不明なクラス名が表示された場合は、プラグインが提供する機能のリストであるexit 3を確認してください。有効な名前は、プラグインのレイヤー実装です：

```text
animation base button canvas counter drag dynamictext filter image image_comic
image_infinity map mask multiplier parallax particles physicsBody physicsCollision
physicsForce pinch scroll shake shape spin spritesheet swipe sync text textinput
vector video video_png web
```

インポートパスにおいて、`--layer <file>[@<class>]` はファイルとそのクラスの兄弟要素をそのままコピーし、以下の置換ルールのみを適用します。

### `--action <key>=<value>` は、そのクラスの `M.actions` をバインドします

繰り返し使用可能です（先頭に `actions.` があっても問題ありません）。デフォルトではプレースホルダーが含まれています。このプラグインの `interaction/defaults/button.lua` は `onTap = ""` を残すため、これがないと生成されたボタンには**伝えるべきアクション名が存在せず**、タップしても `UI.scene` に名前のないイベントとして届いてしまいます。

エクスポート時にエディタ上の実際の名前 (`onTap = "actWitch"`) が書き込まれます。`kwik layer add … --class button --action onTap=actWitch` も同様です。

`layer set --class` は後から `M.properties`（`eventType`、`mask`、`over`）を編集することも可能ですが、アクションのバインディングは**生成時**に行われます。

### `--color` / `--dummy-color`

`--color`は生成された**shape**の塗りつぶしを設定します。`--dummy-color`は`--image`レイヤーに書き込まれた**placeholder image**の塗りつぶしを設定します。どちらも名前付きカラー（`magenta`、`gray`、`white`、`black`、`red`、`green`、`blue`、`yellow`、`cyan`）または`#rrggbb` / `#rrggbbaa`を受け付けます。

### クラスファイルは、単に解析可能なだけでなく、実行可能である必要があります。

クラスは、プラグインの `<group>/defaults/<class>.lua` と `<group>/layer_*.lua` テンプレートからレンダリングされ、その結果がランタイムの要求を満たす必要があります。

- このモジュールは、その `components.kwik.layer_<x>` mixin を通じて自身を返します。通常、テンプレートはその mixin で終了しますが、テンプレートにそれが含まれていない場合（`animation/layer_filter.lua` のように）、CLI がそれを追加します。
- エフェクトクラス（`filter` / `composite` / `generator`）は、そのエフェクトに対応するデータが入力された`filterTable`エントリを保持しており、プラグイン独自の`defaults/filters.json`がパラメータを提供します。

コンパイルが通るだけであっても、Simulatorがページを読み込んだ瞬間にエラーが発生する可能性があるため、この契約はアニメーション仕様内のリファレンス自身のクラスファイルに対してアサートされます。これが [`kwik layer get` / `diff`](#inspecting-a-layer) が存在する理由です。`kwik layer list` はシーンのみを読み取るため、ファイルの内容を表示することができないからです。

**クラスファイル内の置換**。スクリプトにはプロジェクト固有の書き換え処理がハードコードされており、以下のような簡潔な明示的テーブルとして定義されています。

- デフォルト: `emitter_gemini.lua` → `<page>.json` (両方のスクリプトとのパリティ)。そのテキストが存在する場合にのみ適用され、出力時に名前が指定されます。
- `--replace <from>=<to>`はエントリの追加または上書きを行い、`<to>`内の`{page}`はページ名へと展開されます。そのため、デフォルトでは`--replace emitter_gemini.lua={page}.json`と同等になります。
- レイヤーに置換が一切不要な場合は、`--no-replace`を有効にすることで置換機能を完全に無効化できます。

## レイヤーの検査

`kwik layer list`は**シーン**のみを読み取るため、ページが「指定している」レイヤーやクラスを報告します。ファイルの内容そのものを報告するわけではありません。残りの機能については、以下の2つの動詞が対応しています。

```text
kwik layer get <layer> [<book>]   --pages <pages>   --class <name>   --summary   --content
kwik layer diff <layer> [<book>]  --pages <pages>   --against <project>   --summary
```

- **`kwik layer get <layer>`** は、各レイヤーのファイルをパス、サイズ、およびダイジェストと共にプリントします。ダイジェストは DJB2 ハッシュであり、暗号学的なものではないため、`get`/`diff` は暗号化への依存なしに「このファイルはこのリビジョンである」と示すことができます。`--class` は単一のクラスファイルに絞り込み、`--content`（`--src` のエイリアス）はファイルのテキストをプリントします。**`--summary`** は、生のテキストの代わりにクラスの `M.properties` / `M.actions` を意味的に読み取り、`--json` も同様の結果を報告します。
- **`kwik layer diff <layer> --against <project>`** は、2つのプロジェクト間で異なるすべてのコード、`_properties`、または class ファイルについて、統合された行単位の差分を出力します。各ファイルは `identical`、`different`、`only here`、または `only against` として報告されます。

```bash
$K layer get rect_0 --book animation --pages blink --content
$K layer diff rect_0 --book animation --pages blink --against ~/kwik5-sample-books
```

Simulatorでページが起動した際、レイヤーの挙動がリファレンスブックと異なる場合に確認すべき項目です。

## 次へ

- [レイヤーのプロパティ]({{% relref "/kwik_CLI/props" %}}) — `kwik layer set`, `--props-file`, `--unset`
- [削除]({{% relref "/kwik_CLI/remove" %}}) — `layer remove`, `page remove`, `book remove`
- [Books and pages]({{% relref "/kwik_CLI/book_page" %}}) — 作成時も同様のレイヤー/クラスのセマンティクスを維持

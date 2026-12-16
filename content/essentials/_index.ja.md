---
title: エッセンシャルズ
weight: 3
summary: "Kwikを構成する6つの名詞（book、page、layer、class、action、actionCommand）について、それぞれの定義、階層構造、およびディスク上に生成されるファイル形式を解説します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 9cf93b4a4dbad2f9
translated_at: "2026-12-16"
---

Kwikを使用すると、PhotoshopのドキュメントをSolar2Dアプリ内でそのまま活用できます。かつては絵画だったレイヤーは、ランタイムが描画するレイヤーへと変わり、さらにアニメーションやボタン、ビデオといった動作を、これまでのようなプログラミング工程なしで、そのレイヤー自体に持たせることができます。わずか6つの単語で、そのすべてが完結します。

1つのアプリにつき1つのプロジェクトを作成します。プロジェクト内では、描画された要素の横に**book**、**page**、**layer**、**class**が表示され、実行される要素の横に**action**と**actionCommand**が表示されます。

## 概要

| 単語 | 概要 | ディスク上での状態 |
| --- | --- | --- |
| ブック | コンテンツの最上位ユニットであり、Solar2Dがロードする対象です。1つのプロジェクト内に複数のユニットを含めることができます。 | `Solar2D/App/<book>/` — `index.lua` のページ一覧 |
| ページ | ブックの1ページ：読者がページをめくる順番に従ったPSDアートボード | `App/<book>/<page>.lua` — シーン |
| レイヤー | 1ページ内の描画順序に従った、1つの描画可能なオブジェクト。位置、サイズ、およびタッチ操作の単位となります。 | `App/<book>/components/<page>/layers/<layer>.lua` |
| **クラス** | レイヤーが持つ振る舞い：アニメーション、インタラクション、ビデオ、パーティクル、物理演算 | シーン内の `class = { "…" }` によって命名された `…/layers/<layer>_<class>.lua` |
| アクション | ページに属する、名前と順序が定義されたコマンドのリストです。イベントまたはページによって実行されます。 | `App/<book>/models/<page>/commands/<action>.json` |
| **actionCommand** | アクションの1行：カタログ `command` と、それが実行される際の `params` | アクションのJSON内、`actions`において |

**プロジェクト**は、それらすべてを収めるコンテナです。つまり、`.kwik/project.json`、`config.lua`、`main.lua`を含むSolar2Dのフォルダのことです。これは6つの要素のいずれかではなく、それらが存在する場所を指します。

## 入れ子構造の仕組み

```mermaid
classDiagram
  direction LR

  Book *-- Page
  Page *-- Layer
  Layer *-- Class
  Page *-- Action
  Action *-- ActionCommand
  ActionCommand ..> Class : names a command class

  class Book {
    index.lua lists the pages
    env.book picks the open one
  }
  class Page {
    the scene file
    layers, audios, groups, timers, commands
  }
  class Layer {
    draw order, back to front
    position, size, touch target
  }
  class Class {
    behaviour on one layer
    linear, button, video, particles, physics
  }
  class Action {
    a named ordered list
    one JSON per action
  }
  class ActionCommand {
    command: a catalogue entry
    params: what it runs with
  }
```

2本の木がページで出会います：

* **描画の構造** — ブック → ページ → レイヤー → クラス。これはPhotoshopからの書き出し結果です。1つのアートボードが1つのページになり、1つのレイヤーが1つのレイヤーに対応します。「クラス」はエクスポート時には書き出されない追加ファイルであり、後から追加される振る舞いを指します。
* **実行される仕組み** — ページ → アクション → actionCommand。アクションはレイヤーに直接紐付いているわけではありません。アクションはページに属しており、コマンドのパラメータ内でレイヤーを**名前**（`target`, `_target`）で指定することで、そのレイヤーにアクセスします。そのため、一つのアクションでページ全体を制御できますが、レイヤーの名前を変更すると、以前の名前を参照しているアクションが機能しなくなることがあります。

点線で囲まれた部分は注意が必要です。actionCommandはアクションカタログ内の**command class**（`page.autoPlay`, `animation.play`）を指定するものであり、レイヤーが保持する**component class**（`--class button`）とは異なります。これらは同じ単語を使用していますが、異なる名前空間に属しています。詳細は[Two overloaded words](#two-overloaded-words)をご参照ください。

## ファイルと同様です

```text
Solar2D/
├── main.lua                        env.book / env.page decide what opens
└── App/
    └── <book>/                     ← book
        ├── index.lua               the page list, in order
        ├── <page>.lua              ← page (the scene)
        ├── components/<page>/
        │   ├── layers/<layer>.lua            ← layer
        │   ├── layers/<layer>_<class>.lua    ← class
        │   └── audios/ groups/ timers/ variables/ joints/ page/
        ├── assets/
        │   ├── model.lua           which page and layer use which file
        │   ├── images/<page>/      image layers
        │   └── audios/ sprites/ particles/ videos/ fonts/ www/
        ├── commands/               generated command code
        └── models/<page>/commands/ ← action, one JSON per action
```

## ブック

コンテンツおよびロードの単位です。`Solar2D/main.lua`における`env.book`は、シミュレーターで開く対象であり、`Solar2D/App/bookstore.lua`はブックテーブルの背後にあるマニフェストです。その`bookignored`リストによって、表示したくないブックを非表示にできます。一つのプロジェクト内にゲームと絵本を共存させ、それぞれを独立した状態に保つことが可能です。

詳細はこちらをご覧ください：CLIについては[Books and pages]({{% relref "/kwik_CLI/book_page" %}})、ブックテーブルについては[Page View]({{% relref "/kwik_editor/page" %}})、そしてそれらを切り替えるマニフェストについては[Bookstore]({{% relref "/oss/bookstore" %}})をご参照ください。

## ページ

1つの画面：シーンファイルと、それに関連するコンポーネントフォルダで構成されます。ページは、自身の `layers`（描画順）、`audios`、`groups`、`timers`、`variables`、`joints`、および宣言された `commands` のリストを所有します。ページはランタイムによってめくられるため、`index.lua` における順序がそのまま読書順となります。

詳細はこちらをご覧ください：[Page View]({{% relref "/kwik_editor/page" %}}) および [Books and pages]({{% relref "/kwik_CLI/book_page" %}}) の `kwik page add`

## レイヤー

描画とタッチの最小単位です。レイヤーテーブルには描画順（最後の行が最前面に描画されます）でリストされます。グループ内のレイヤーはインデントされ、`parent/child`として扱われます。イメージレイヤーは`assets/images/<page>/<layer>.png`を描画し、シェイプレイヤーは長方形、楕円、または生成されたテキストを描画します。どちらのレイヤーにもクラスを持たせることができます。

詳細はこちら：[レイヤーの追加]({{% relref "/kwik_CLI/layer_add" %}})、[レイヤーのプロパティ]({{% relref "/kwik_CLI/props" %}})、[ネストされたレイヤー]({{% relref "/kwik_CLI/nested_layers" %}})、[コンポーネントビュー]({{% relref "/kwik_editor/components" %}})。

## クラス

レイヤーと同じ場所に配置する単一のファイルとして、ビヘイビアを定義します。`<layer>_<class>.lua`。シーンはレイヤーが持つクラスの名前（`{ rect_0 = { class = { "linear", "button" } } }`）を指定するため、レイヤーにアニメーションとタップ機能を同時に持たせることができ、同じクラスを複数のレイヤーに適用することも可能です。プラグインはテンプレートとデフォルト値からクラスをレンダリングするため、すべてのクラスファイルは同様の構造となり、その`properties`テーブルがインターフェースのすべてとなります。

詳細については、クラスのトークンとクラスのページについては [Component View]({{% relref "/kwik_editor/components" %}}) を、ランタイム側については [Components]({{% relref "/advanced/components" %}}) を、独自のクラスを作成する方法については [Custom class]({{% relref "/advanced/custom_class" %}}) をご覧ください。

## アクション

ページに属する、名前付きの順序付けられたコマンドリストです。JSON形式で保存され、アクションごとに1つのファイルとして管理されます。アクションパネルで編集を行いますが、**Save** をクリックするまで変更は保存されません。レイヤー上のクラスによって実行されるか、あるいは別のコマンドから指定されることで、アクションが実行されます。

```json
{"actions":[{"command":"animation.play","params":{"_target":"","target":"rect_0_linear"}}],"name":"play"}
```

詳細はこちらをご覧ください：パネルとカタログについては[Actions]({{% relref "/kwik_editor/actions" %}})、CLIについては[Command actions]({{% relref "/kwik_CLI/command_actions" %}})と[kwik command]({{% relref "/kwik_CLI/commands" %}})をご参照ください。

## アクションコマンド

アクションの1行：カタログの正確に1行分である `command` — `<class>.<verb>` に、その行が実行される `params` を加えたものです。アクションには、追加した順序で任意の数の行を保持させることができます。propsテーブルは、選択された行を編集します。`_target` は、コマンドテンプレートが `{{target}}` として置換するパラメータです。

詳細については、各コマンドとそのパラメータに関する[Actions]({{% relref "/kwik_editor/actions" %}})および、クリックせずに1つのactionCommand行(`--action <name> --index <n>`)を指定する方法については[editor select]({{% relref "/kwik_CLI/editor_select" %}})をご覧ください。

## エディターのウィンドウ

エディタそのものがシミュレーターとして機能します。プロジェクトを実行しながら、編集中のページの上にパネルを表示します。上部バーにある3つのアイコンで表示を切り替えられます — <img src="{{< ref-img "./img/icons/toolLayer_over.png" >}}" width="22"> レイヤー
<img src="{{< ref-img "./img/icons/actions_over.png" >}}" width="22"> actions,
<img src="{{< ref-img "./img/icons/toolAssets.png" >}}" width="22"> assets — and one page of one book is open at a
以下はすべて、その1ページのパネルです。そのため、ボタンの使い方を覚える前に、まずは6つの名詞を理解しておく必要があります。

| エディタ内の単語 | 表示内容 | 詳細を見る |
| --- | --- | --- |
| **ページビュー** | 左側の列にプロジェクトのブックが表示され、その隣に開いているブックのページが閲覧順に並びます。ページを選択すると、そのページが開きます。 | [ページビュー]({{% relref "/kwik_editor/page" %}}) |
| **コンポーネントビュー** | 開いているページの6つのテーブル — `Layer`, `Audio`, `Group`, `Timer`, `Var`, `Joint` — **class tokens**を持つレイヤーの行、`ALL`のクラスフィルター、そしてコンポーネントファミリーの**左ツールバー** | [コンポーネントビュー]({{% relref "/kwik_editor/components" %}}) |
| **アセットビュー** | アセットフォルダはタブ形式（audio、particles、sprites、SyncText、video）で表示され、各ファイルは1行ずつ、サブフォルダは `folder/name` として表示されます。 | [アセットビュー]({{% relref "/kwik_editor/assets" %}}) |
| **アクションパネル** | ページ上部の操作（その下に `New` / `Copy` / `Paste` / `Delete`）、コマンドパレット `commandView`（コマンドクラスごとに1行）、`commandbox` に表示される選択されたクラスのエントリ、`actionCommandTable` に表示される実行中のアクションの行、そして選択された行のパラメータが **props table** に表示されます。**Delete**、**Save**、**Cancel** は実行中のアクションに適用されます。 | [アクション]({{% relref "/kwik_editor/actions" %}}) |
| **プロパティ一覧** | 選択されている行のパラメータ — コマンドの `params` またはクラスの `properties` | [レイヤーのプロパティ]({{% relref "/kwik_CLI/props" %}}) |

### ページビュー

<img src="{{< ref-img "./img/book-and-page-tables-labelled.png" >}}" width="860" class="popup-image">

左側にブック、その隣に開かれたブックのページが表示されます。タブバーの左側にある赤いボックス内の4つのアイコンは、画面に表示される内容を以下の順序で切り替えます：**Page View**（フォルダ — このテーブル）、**Component View**、**Action panel**、そして**Asset View**です。プロジェクトには任意の数のブックを追加でき、`App/bookstore.lua`によってこのテーブルに表示するブックを選択できます。

### コンポーネントビュー

<img src="{{< ref-img "./img/component-view-labelled.png" >}}" width="760" class="popup-image">

**1 · 左側のツールバー**では、コンポーネントクラスを選択します。各アイコンは「ファミリー」を表しており、アイコンをクリックするとその中の「バリアント」が2行目に表示されます。バリアントを選択すると、選択中のレイヤーにそのクラスが適用されます。上から順にファミリーの一覧を表示します：

| アイコン | ファミリー | 開いたバリアント |
| --- | --- | --- |
| <img src="{{< ref-img "./img/icons/toolPageColor.png" >}}" width="24"> | レイヤー | `Properties`, `Lang`, `addCode` — コンポーネントではなく、レイヤー独自のファイルです |
| <img src="{{< ref-img "./img/icons/toolLayerColor_over.png" >}}" width="24"> | **置換** | Counter, DynamicText, InputText, Map, Mask, Multiplier, Particles, Sprite, Sync, Text, Vector, Video, Web |
| <img src="{{< ref-img "./img/icons/toolAnimColor_over.png" >}}" width="24"> | **アニメーション** | Linear, Blink, Bounce, Pulse, Rotation, Tremble, Switch, Filter, Path |
| <img src="{{< ref-img "./img/icons/toolInterColor_over.png" >}}" width="24"> | **インタラクション** | ボタン、キャンバス、ドラッグ、ピンチ、パララックス、スクロール、スピン、シェイク、スワイプ |
| <img src="{{< ref-img "./img/icons/toolPhysicsColor_over.png" >}}" width="24"> | **物理演算** | 物理演算、ボディ、衝突、フォース、ジョイント |
| <img src="{{< ref-img "./img/icons/toolShapeColor_over.png" >}}" width="24"> | **シェイプ** | new_rectangle, new_text, new_ellipse, new_image — レイヤーを追加します（既存のレイヤーを装飾するものではありません） |
| <img src="{{< ref-img "./img/icons/toolTrashColor_over.png" >}}" width="24"> | **ゴミ箱** | 開く必要はありません。アイコンをクリックするだけで、選択したレイヤーを削除できます。 |

**2 · 6つのコンポーネントテーブル**は、上部に表示されている `Layer`、`Audio`、`Group`、`Timer`、`Var`、`Joint` のラベルです。これらは単一のテーブルのフィルターではなく、それぞれ独立した6つのテーブルです。`Layer` にはページのレイヤー、`Audio` にはサウンド、`Timer` にはタイマーがリストされます。その下の `ALL` は、レイヤーテーブルのクラスフィルターです。

**3 · レイヤーテーブル**には、描画順に従って各レイヤーが1行ずつ表示されます（最後の行が最前面に描画されます）。行の横にあるクラス・トークン（鉛筆のアイコン）は、そのレイヤーが現在保持しているクラスを示しています。トークンをクリックするとそのクラスのプロパティが開き、名前をクリックするとレイヤーが選択されます。

レイヤーの行を**2本指でタップ**（または右クリック、⌘-click — エディタ上ではこれら3つはすべて同じジェスチャとして扱われます）すると、その行のコンテキストメニューが開きます。メニューには**Rename**、**Edit**、**In vscode**、**Copy**、**Paste**、**Delete**が含まれ、その行が生成されたシェイプである場合は**Create**も表示されます。なお、複数選択時やクラスのトークンの場合は、Renameは非表示になります。

### コンポーネントの編集: アニメーション → Linear

バリアントを選択するとクラスが作成され、ページの横にプロパティが表示されます。

<img src="{{< ref-img "./img/component-editing-linear.png" >}}" width="760" class="popup-image">

**1** 左側のツールバーで選択したファミリーが展開されます（ここでは Animations → Linear）。**2** クラスが選択されたレイヤーの行に適用されるため、その行がハイライトされ、クラスのトークンが付与されます。**3** プロパティテーブルには、そのクラス独自のプロパティ — `target`, `duration`, `easing`, `loop`, `resetAtEnd`, `reverse` — が表示されます。**4** A→Bテーブルは、同じクラスを2つのキーフレームとして読み取ったもので、1つの列につき1つの終点を示します。**5** **Save** を押すと `<layer>_linear.lua` が書き込まれ、**Cancel** を押すと編集内容は破棄されます。

**Save** をクリックするまで、変更は保存されません。バリアントの選択から保存までの間、パネルはメモリ上のモデルを編集している状態であるため、**Cancel** を選択してもプロジェクトには一切影響を与えません。

### アクションパネル

<img src="{{< ref-img "./img/action-panel-labelled.png" >}}" width="760" class="popup-image">

6つのセクションで構成されており、すべて同じオープンページを表示しています。**1** `commandView` はコマンドパレットで、コマンドクラスごとに1行で表示されます。**2** `actionTable` はこのページが持つアクションです（ここでは `play` が1つあります）。**3** `commandbox` は、パレットで選択したクラスのエントリです。**4** `actionCommandTable` は、開いているアクションの行です（ここでは `animation.play rect_0_linear` が1行あります）。**5** はプロパティテーブルで、選択された行のパラメータ（`_target` とその値）を表示します。**6** はレイヤーテーブルです。これは変更されないため、アクションが開いている間でもコマンドのターゲットを確認できます。

**アクションの選択** `actionTable` 内のアクションの行をクリックして選択し、**Edit** をクリックして開きます。現在開いているアクションの内容が `actionCommandTable` およびプロパティテーブルに表示されており、下部にある **Delete**、**Save**、**Cancel** はそのアクションに対して適用されます。**Save** をクリックすると `models/<page>/commands/<action>.json` が書き込まれ、**Cancel** をクリックするとファイルには何も変更されません。アクションの行を**2本指でタップ**すると、レイヤーテーブルと同じジェスチャーで、そのアクション独自のコンテキストメニューが開きます。

<img src="{{< ref-img "./img/action-table-new.png" >}}" width="700" class="popup-image">

テーブルの下にある**New**、**Copy**、**Paste**、**Delete**は、ページの操作を実行します。**New**をクリックすると名前の入力が求められ、**Continue**をクリックすると編集画面が開きます（上記のコールアウト1および2を参照）。

{{% notice tip %}} **Esc**キーでキャンセル、**Cancel**をクリックするとパネルが閉じ、元の状態に戻ります。これはアクションパネル、プロップのポップアップ、または実行中のアクションを終了する標準的な方法です。どちらの方法でも解決しない場合は、Simulatorをリロードして作業を続行してください。

| プラットフォーム | シミュレーターをリロードしてください |
| --- | --- |
| macOS | <kbd>⌘</kbd> + <kbd>R</kbd> |
| Windows | <kbd>Ctrl</kbd> + <kbd>R</kbd> |

**Save** をクリックするまで内容は保存されないため、保存していない編集内容がリロードによって失われることはありません。 {{% /notice %}}

### アセットビュー

<img src="{{< ref-img "./img/asset-view.png" >}}" width="620" class="popup-image">

オーディオテーブルを開いた状態のアセットタブです。各行は `short/Crickets.wav`、`long/Gentle-Rain.mp3` といったファイルそのものであり、名前には `assets/model.lua` と全く同じ形式でサブフォルダが含まれています。

## PSDからランタイムへ

1. **Photoshop** — 1ページにつき1つのアートボード、1つのKwikレイヤーにつき1つのPhotoshopレイヤーを使用します。Kwik Exporterがそれらを記述したJSONを出力します。
2. **エクスポート** — `App/<book>/index.lua`、`<page>.lua`、および`components/<page>/layers/*.lua`を書き出します。これらのファイルはエクスポートによって作成されるため、再度エクスポートを行うと上書きされます。
3. **Editor** — エクスポーターでは判別できない情報（レイヤーのクラス、アクションとそのコマンド、レイヤーに紐付けられたアセットなど）を追加できます。
4. **ランタイム** — Solar2Dがブックを読み込み、ページを表示すると、シーン内のレイヤーが構築され、各レイヤーのクラスが適用され、アクションがバインドされます。

その構成によってファイルツリーの仕組みが説明できます。エクスポートされたファイルはすべて `components/` の下に配置され、その後に作成したアセットは `models/`、`commands/`、`assets/` に格納されます。

## 2つの多義語

**class.** *component* クラスは、レイヤー（`linear`, `button`, `video`, `particles`, `physics`）上の振る舞いを定義するもので、`kwik layer add --class` が指定するものです。*command* クラスは、アクションカタログの行（`page`, `animation`, `layer`, `physics`, …）であり、アクションパネルの `commandView` がグループ化する対象です。これらは互換性ではなく、`kwik editor select --class` は最初のクラスのみを扱います。

**command.** これには、カタログのエントリ（`animation.play`）、アクションの行を編集するCLIの動詞（`kwik command`）、または、自身の `commands = { … }` にページの名前をリストしてコードをロードさせるための名前、のいずれかの意味があります。修飾語がない場合は、カタログのエントリを指します。

## 次のステップへ

* [はじめに]({{% relref "/get_started" %}}) — インストール、スキャフォールディング、実行。
* [Kwik Editor]({{% relref "/introduction/kwik_editor" %}}) — プログラムとしてのエディタ
* [Kwik CLI]({{% relref "/kwik_CLI" %}}) — 同一のプロジェクトをターミナルから操作できます。
* [Asset View]({{% relref "/kwik_editor/assets" %}}) — オーディオ、スプライト、パーティクル、同期テキスト、ビデオ。

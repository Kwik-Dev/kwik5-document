---
title: "コンポーネントビュー"
chapter: true
weight: 2
summary: "コンポーネントビュー：開いているページのレイヤー、アクション、アセットの各テーブル、およびレイヤーが保持するクラスを表示します。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: f06e3ae20cff13ee
translated_at: "2026-12-16"
---

Component Viewには、選択したページのレイヤー一覧（レイヤーテーブル）、アクション一覧、およびアセット一覧が表示されます。テーブルの左側にあるアイコンは、上部バーにある以下のアイコンです。

- レイヤーアイコン

  <img src="{{< ref-img "./img/icons/toolLayer_over.png" >}}" width="48" class="popup-image">

上部のバーには以下のアイコンが表示されます。左側はレイヤーアイコン、中央はアクションテーブルを表示する[action icon](../actions)、右側はアセットを表示する[asset icon](../assets)です。

<div style="display: flex;justify-content: space-evenly;width:200px">
<img src="{{< ref-img "./img/icons/toolLayer_over.png" >}}" width="48" class="popup-image">
<img src="{{< ref-img "./img/icons/actionsColor.png" >}}" width="48" class="popup-image">
<img src="{{< ref-img "./img/icons/toolAssets.png" >}}" width="48" class="popup-image">
</div>
<br>

レイヤーテーブル

  <img src="{{< ref-img "./img/component-view.png" >}}" width="960" class="popup-image">

これら3つのアイコンで**ビュー**を選択します。Component View内にある2行目のラベルでは、開いているページの**コンポーネントテーブル**（`Layer`、`Audio`、`Group`、`Timer`、`Var`、`Joint`、`kwik/editor/parts/selectors.lua:152-157`）を選択できます。これらは単一のテーブルのフィルターではなく、それぞれ独立したテーブルです。例えば、`Layer`タブはレイヤーを、`Audio`タブはページのオーディオを、`Timer`タブはタイマーをリストアップします。

## レイヤーテーブル

開いているページの各レイヤーが1行ずつ、ページシーンにリストされている順序で表示されます。この順序は描画順序を表しており、最後の行が最前面に描画されます。グループに属するレイヤーは、親レイヤーの下にインデントされ、先頭に `├` （最後のチャイルドの場合は `└` ）が付与されます。これにより、個別のパネルを表示することなく、テーブル内でネストされたグループを確認できます。

各レイヤーの下には、そのレイヤーが持つクラスごとにアイコンまたはテキストラベルの**クラストークン**が表示されます。トークンをクリックすると、そのレイヤー内の特定のクラスが選択されます。1つのレイヤーに複数のクラスが含まれている場合に、そのクラスのプロパティにアクセスする方法です。レイヤー名自体をクリックすると、レイヤー全体が選択されます。

テーブルの上の `ALL` はクラスフィルター（`kwik/editor/parts/selectLayerFilter.lua`）です。これですべてのレイヤーを表示したり、クラスを選択してそのクラスを持つレイヤーのみをテーブルに絞り込んだりできます。

## レイヤーのソースについて

ページのレイヤーは、そのシーンファイル `components.layers` のリスト `Solar2D/App/<Book>/<page>.lua` です。各エントリはレイヤー名をキーとしたテーブルになっており、そのレイヤーにアタッチされているビヘイビアの名前を記した `class` リストが含まれています。

```lua
local scene = require('controller.scene').new(sceneName, {
  components = {
    layers = {
      { bg = {} },
      { rect_0    = { class = { "linear" } } },
      { ellipse_0 = { class = { "linear" } } },
    },
    audios = {}, groups = {}, timers = {}, variables = {}, joints = {}, page = {}
  },
  commands = {},
})
```

ページの残りのコンポーネントデータは、各コンポーネントの種類ごとに分けられたフォルダとして、ページの隣に保存されています。具体的には `Solar2D/App/<Book>/components/<page>/`、`layers`、`audios`、`groups`、`joints`、`page`、`timers`、および `variables` の中に格納されています。ブック全体の画像、フォント、オーディオ、ビデオは `Solar2D/App/<Book>/assets/` に保存されており、[asset table](../assets) に記載されているのはこれらのアセットです。

## レイヤーを右クリック

選択したレイヤーの行を右クリックすると、コンテキストメニューが表示されます。メニューにはエディタ独自のボタン（`kwik/editor/parts/buttons.lua`, `_contextMenus`）が含まれています。

| エントリー | 機能について |
|---|---|
| **新機能** | シェイプレイヤー（`rectangle`、`ellipse`、または`text`）を追加します — （エディタが兄弟レイヤーを追加できるレイヤーに対してのみ利用可能です） |
| **名前を変更** | シーンファイル内のレイヤー名を変更します。複数選択時やクラス・トークンの場合には使用できません。 |
| **編集** | アンカーポップアップが表示されているレイヤーを `move`、`scale`、または `rotate` で選択します |
| **コピー** / **貼り付け** | 選択したレイヤーをコピーして、ページに貼り付けます |
| **削除** | ページからレイヤーを削除します |
| **VS Code で** | Visual Studio Code でページのシーンファイルを開きます |

## クラス

クラスとは、レイヤーが持つことができる振る舞いのことです。アニメーション、インタラクション、物理ボディ、あるいは置き換えなどがこれに当たります。上記のコードスニペットにある `class = { "linear" }` はその一例です。一つのレイヤーには複数のクラスを持たせることができ、また同じクラスを多くのレイヤーに適用することも可能です。そのため、上記のテーブルはレイヤーごとに機能し、クラスのページはそれらとは別にドキュメント化されています。

- [アニメーション](animation/)
- [インタラクション](interaction/)
- [レイヤーのプロパティ](layer/)
- ページコンポーネント — [audio](page/audio.md), [group](page/group.md), [timer](page/timer.md), [variable](page/variable.md)
- [Physics](physics/) — [joints](physics/joints.md)
- [プロパティピッカー](property-pickers/)
- [Replacement](replacement/) — [dynamic text](replacement/dynamicText.md)、[input text](replacement/inputText.md)、[particles](replacement/particles.md)、[sprite sheet](replacement/spritesheet.md)、[sync audio and text](replacement/sync_audio_and_text.md)
- [Shape](shape/)

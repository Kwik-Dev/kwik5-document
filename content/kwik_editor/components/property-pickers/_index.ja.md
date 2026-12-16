---
title: "プロパティピッカー & ヘルパー"
chapter: true
weight: 8
translation: machine
translated_model: gemma4:26b-mlx
source_hash: a180aaeae16b5955
translated_at: "2026-12-16"
---

Kwik editorのすべてのプロパティパネルは、**ラベル + 値**の行で構成されています。左側にラベル、右側にネイティブのテキストフィールドが表示されます。テキストフィールドに直接入力することで、値を編集できます。ここで重要なのは、**ラベルをタップする**操作です。多くのプロパティにおいて、ラベルをタップすることで、値を形式通りに入力する代わりに、ピッカーやテーブル、トグルヘルパーを表示させることができます。

配線は [`kwik/editor/parts/basePropsControl.lua`](https://github.com/Kwik-Dev/kwik5-plugin/blob/develop/kwik/editor/parts/basePropsControl.lua) 内の `M.handler` という一つのテーブルで管理されています。このページでは、そのテーブルが何を制御しているかをリストアップし、その後 kwik5-sample-books に含まれる `animation` サンプルブックの **Blink** ページに沿って解説します。

{{% notice note %}} ここにあるサンプルプロジェクトは [kwik5-sample-books](https://github.com/Kwik-Dev/kwik5-sample-books) の `Solar2D/` で、`main.lua` 上で `env.book = "animation"` と `env.page = "blink"` を使用して開いています。スクリーンショットは、デスクトップのシミュレーター（"Kwik Editor Landscape" スキン）でエディタを実行している様子です。{{% /notice %}}

## ラベルがヘルパーに変わる仕組み

```
*Props / properties table            (one row per property)
        │
        ▼  baseProps:createTable()
label text object + native text field
        │
        ▼  baseProps:setHandler(UI, prop, obj)
tap listener is attached to the LABEL, chosen by prop.name / value type
        │
        ▼  baseProps:tapListener(event, type)
basePropsControl.handler[type](event, self)
        │
        ▼
picker / table / popup / inline toggle
        │
        └─ callback writes obj.field.text  (and often the live scene object)
```

- [`kwik/editor/parts/baseProps.lua`](https://github.com/Kwik-Dev/kwik5-plugin/blob/develop/kwik/editor/parts/baseProps.lua) 内の `setHandler` は、プロパティ名または値の型（`boolean`）からハンドラーキーを決定します。
- `classProps.lua`はクラスエディターのデフォルトセットを上書きします。例えば、`x`/`y`はエディターが`animation`または`physics`の場合にのみ、位置ポップアップが表示されるようになります。
- `_target`, `over`, `mask`, `dropArea`, `_filename`, `sheetInfo`, `to`, `numFrame`（および物理演算の `_body`, `_bodyA`, `_bodyB`）は**レイヤー値**であるため、ラベルを指定することでレイヤーテーブルが開かれます。
- ピッカーのコールバックはすべて `obj.field.text` を割り当てます。**Save** をクリックするまでは、パネルが信頼できる唯一の情報源（source of truth）となります。

## アニメーションサンプルブックのBlink

`App/animation/components/blink/layers/rect_0_blink.lua` は、レイヤーのアニメーションを定義します：

```lua
M.properties = {
  type = "", target = "rect_0",
  autoPlay = true, delay = 1000, duration = 500,
  loop = 3, reverse = false, resetAtEnd = false,
  easing = "inOutBack",
  xSwipe = false, ySwipe = false, useLang = false,
}
M.from = { x = nil, y = nil, alpha = nil, rotation = nil, xScale = nil, yScale = nil }
M.to   = { x = nil, y = nil, alpha = nil, rotation = nil, xScale = nil, yScale = nil }
```

エディターによって、それは4つのパネルとレイヤーリストに変換されます。

<img src="{{< ref-img "./img/blink-editor.png" >}}" width="1130" class="popup-image">

緑色のストリップはピッカーまたはリストを開き、青色のストリップはその場でブール値を反転させ、オレンジ色のストリップはアクションメニューを開きます。グレーのストリップはハンドラーのないプレーンテキストフィールドです。

### 12個のクラスプロップの行

| ラベル | サンプル内の値 | ラベルをタップする | 出力先 |
| --- | --- | --- | --- |
| `_target` | `rect_0` | `layer` ハンドラー | コンポーネントビュー + レイヤーテーブル：別のレイヤーを選択 |
| `_type` | 翻訳するテキストを入力してください。 | — | 自由入力フィールド |
| `autoPlay` | `true` | `boolean` ハンドラー | 値がすぐに `false` に切り替わります |
| `delay` | `1000` | — | 数値フィールド (ミリ秒) |
| `duration` | `500` | — | 数値フィールド (ミリ秒) |
| `easing` | `inOutBack` | `easing` ハンドラー | カーブのプレビュー機能付きのイージンググリッド |
| `loop` | `3` | — | プレーンフィールド |
| `resetAtEnd` | `false` | `boolean` ハンドラー | インラインのトグル |
| `reverse` | `false` | `boolean` ハンドラー | インラインのトグル |
| `useLang` | `false` | `boolean` ハンドラー | インラインのトグル |
| `xSwipe` | `false` | `boolean` ハンドラー | インラインのトグル |
| `ySwipe` | `false` | `boolean` ハンドラー | インラインのトグル |

右側の列には、さらに2つの行があります。

| パネル | ラベル | ラベルをタップする | 出力先 |
| --- | --- | --- | --- |
| リファレンスポイント | `referencePoint` | `referencePoint` ハンドラー | 9項目のアンカーリスト (Center, TopLeft, …) |
| リファレンスポイント | `deltaX`, `deltaY` | — | プレーンなフィールド |
| 完了時 | `onComplete` | `action` ハンドラー | アクションメニュー (`New` / `Select`) → アクションエディタ |
| A から B へ | `x`, `y` | — (キャンバス上でA/Bのポイントをドラッグします) | ポイントドラッグによって同期されるプレーンフィールド |
| A から B へ | `alpha`, `xScale`, `yScale`, `rotation` | — | プレーンなフィールド |

### ピッカーの動作イメージ

イージング — `easing`をワンクリックすると、グリッドが画面中央に表示されます。カーブをタップすると、その名前がフィールドに入力され、ピッカーが閉じます。

<img src="{{< ref-img "./img/blink-easing-picker.png" >}}" width="960" class="popup-image">

リファレンスポイント — `baseSelector` ピッカーによってリスト形式でレンダリングされた、同じパネル。

<img src="{{< ref-img "./img/blink-reference-point-picker.png" >}}" width="960" class="popup-image">

`_target` — `layer` ハンドラーはレイヤーテーブルを表示（コンポーネントビューを開く）するため、値を直接入力する代わりに、ページのレイヤーから選択することができます。

<img src="{{< ref-img "./img/blink-layer-picker.png" >}}" width="960" class="popup-image">

`onComplete` — `action` ハンドラーが最初にコンテキストメニューを開き、`New` がアクションを作成して、`Select` が既存のアクションを一覧表示します。

<img src="{{< ref-img "./img/blink-action-menu.png" >}}" width="960" class="popup-image">

## ハンドラーテーブルの全一覧

`M.handler`は、ラベルが付与される可能性のある動作の閉じた集合です。「Trigger」は、`setHandler`が一致するプロパティ名または値の形状です。

| ハンドラーキー | 機能 | トリガー | 開く / 実行する | 利用実績 |
| --- | --- | --- | --- | --- |
| `url` | `tapListenerURL` | `url`, `_filename`, `sheetInfo` | class `path`: 指定された `.json` パスに対するネイティブのファイルダイアログを表示します。それ以外の場合は、クラスでフィルタリングされたアセットテーブル（`assetsSelector`）（スプライト、ビデオ、オーディオなど）を返します。 | ビデオ/オーディオ素材、スプライトシート、パスアニメーション |
| `layer` | `tapListenerLayer` | `onTapLayerSet`: `_target`, `over`, `mask`, `dropArea`, `_filename`, `sheetInfo`, `to`, `numFrame`; 物理演算 `_body`, `_bodyA`, `_bodyB` | コンポーネントビュー + レイヤーテーブル（`UI.scene.model.components.layers`から生成） | アニメーション `_target`、リプレイスメントマスク／ドロップエリア、物理ボディ |
| `color` | `tapListenerColor` | `color` または `Color` を含むすべての名前 | `colorPicker`; **ダブルタップ**すると、代わりにスポイトツールが開きます | パンくずリストの色、シェイプ/テキストの塗りつぶし色、レイヤーの色プロパティ |
| `audio` | `tapListenerAudio` | アクションコマンド `audio` | コンポーネントビュー + オーディオテーブル | アクションコマンド `_target` |
| `imageFile` | `tapListenerImage` | `imageFile` | `editor.parts.imagePicker`; ファイル名と`imageFolder`の両方を書き込みます | `image`タイプのフィルターエフェクト |
| `action` | `tapListenerAction` | `onTapActionSet`: `onComplete` (class props)、および `onTap`、`onMoved`、`onDropped`、`onReleased`、`onCollision` (action box) | `buttonContext` メニュー (`New` / `Select`) → アクションテーブル / アクションエディタ | アニメーション `onComplete`、インタラクション・コールバック |
| `posXY` | `tapListenerPosXY` | エディタのクラスが `animation` または `physics` の場合、`x`、`y` となります | ポイントA / ポイントBのドラッグ操作によるポップアップ表示。また、シーン内の `bodyA.x` / `bodyB.x` を置換します。 | 物理ボディの位置、アニメーションポイントの編集 |
| `group` | `tapListenerGroup` | `others` | コンポーネントビュー + グループテーブル | グループ値プロパティ |
| `variable` | `tapListenerVariable` | `variable` | コンポーネントビュー + 変数テーブル | 変数の読み書きを行うアクションコマンド |
| `valueType` | `tapListenerValueType` | アクションコマンド `valueType` | 変数の値の型を選択するラジオグループ | アクションコマンド `valueType` |
| `boundaries` | `tapListenerShape` | *(現在、プロパティはありません)* | 指定されたアクションボックスのアクションテーブルを開きます | 予約済み / レガシー |
| `easing` | `tapListenerEasing` | `easing` | パネルの左側に配置された `editor.picker.easing` グリッド | アニメーションとパーティクルのイージング |
| `filters` | `tapListenerFilters` | `_effect` | `editor.picker.filters` (フィルター / 合成 / ジェネレーター) | Filter animation クラス |
| `anchor` | `tapListenerAnchor` | `anchorX`, `anchorY` | `anchorPopupController` (オブジェクトのアンカーポイント) | レイヤー / シェイプの変形 |
| `valuePopup` | `tapListenerValuePopup` | `alpha`, `blendMode`, `height`, `width`, `x`, `y`, `rotation`, `xScale`, `yScale`, `randXStart/End`, `randYStart/End` | `valuePopupController` 数値ダイヤル/ポップアップ | アニメーションや物理演算の対象外としてプロパティを変換 |
| `pageEffect` | `tapListenerGotoEffect` | アクションコマンド `pageEffect` | `editor.picker.gotoSceneEffect` リスト | `page.gotoPage` エフェクト |
| `pageName` | `tapListenerGotoName` | アクションコマンド `pageName` | `editor.picker.gotoScenePageName` ページ一覧 | `page.gotoPage` ターゲット |
| `referencePoint` | `tapListenerReferencePoint` | `referencePoint` | `editor.picker.referencePoint` リスト | アニメーション / レイヤーオプション |
| `attachToEdge` | `tapListenerCheckbox` | `attachToEdge` | `editor.picker.checkbox_responsive` (レスポンシブ チェックボックス) | レスポンシブレイアウトのプロパティ |
| `boolean` | `tapListenerBoolean` | 値がブール値であるすべてのプロパティ | フィールド内で `true` / `false` を切り替えます（ポップアップは表示されません） | 任意のbooleanプロパティ |
| `numFrames` | `tapListenerNumFrames` | `numFrames` | フィールドの変更に合わせて、シートの幅と高さを再計算します | スプライトシート |

以下の3つのピッカーは、`M.handler` を通じては一切アクセスできません：

- `editor/picker/name.lua` — 名前変更および作成フローで使用されるダイアログ
- `editor/picker/confirmation.lua` — 名前変更およびページアイコンのフローにおける、はい/いいえのダイアログ
- `editor/picker/jsonSelector.lua` — シェイプエディターのJSONピッカー

## パネルの読み込み

Blinkだけでなく、すべての`*Props`パネルに適用されるいくつかのルール：

1. **フィールドではなく、ラベルをタップしてください。** フィールドはネイティブのテキスト入力欄であるため、タップするとテキストの編集が始まってしまいます。
2. **グレーの行は「直接入力」してください。** `delay`、`duration`、`loop` はエディタが保存時に解析する数値です。単位を選択するツールはありません。
3. **Boolean型は、新しいウィンドウやファイルを開くことはありません。** ラベルをクリックすると値が反転し、新しい値が即座に反映されます。
4. **`_name` / `_target` / `_type` / `_file` プレフィックス**は内部キー（`name`, `target`, `type`, `filename`）であり、パネル内でソートされたリストの最上部に表示されるよう、名前が自動的に変更されます。`_target`はテーブルを開くためのキーです。
5. **ピッカーによるフィールドへの書き戻し**：ほとんどのピッカーはパネル内の表示を変更するだけで、実際のデータ（`*Props`）を書き込むのは**Save**です。プレビューには、塗りつぶしの色（`basePropsControl.enableFillColor`、アニメーションエディタでは無効）と、イメージピッカー（`targetObject.fill`）の2つが即座に反映されます。

## サンプルブックで試してみましょう

```lua
-- Solar2D/main.lua
env.book = "animation"
env.page = "blink"
env.mode = "development"
```

Solar2D Simulatorでプロジェクトを開き、上部バーにあるレイヤーアイコン（コンポーネントビュー）をクリックして `rect_0` を選択します。すると、右側にBlinkクラスのエディタが開きます。アニメーションのサンプルでは、`App/animation/components/blink/layers/rect_0_blink.lua`（`class = "blink"`）にBlinkクラスが割り当てられています。

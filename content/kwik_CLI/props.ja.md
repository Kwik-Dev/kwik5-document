---
title: "レイヤーのプロパティ"
chapter: true
weight: 8
translation: machine
translated_model: gemma4:26b-mlx
source_hash: b1eeac3f81e3645b
translated_at: "2026-12-16"
---

`kwik layer set` は、エクスポートされたジオメトリには一切手を加えることなく、レイヤーの*プロパティ*を編集します。これは、レイヤー編集における永続的な手法です。

```text
kwik layer set <layer> [<book>] --pages <pages> key=value [key=value…]
                                  [--props-file <path>] [--class <name>] [--unset <key>…]
                                  [--project <path>] [--dry-run] [--json]
```

- **`--class`なし** — レイヤーのプロパティを更新します。つまり、`<layer>_properties.lua`を書き込みます。ページ内に生成されたレイヤーしか存在しない場合は、新たに作成します。
- **`--class`を使用** — クラスファイルの`M.properties`を更新します。`layerOptions.<key>`は`M.layerOptions`のアドレスを指定します。

`set`には`--pages`が必要です。レイヤーは位置引数であるため、ページはフラグからのみ指定できます。

## 書き込み可能なファイルはどれですか？

プロパティの保存領域は2種類あり、それぞれ異なる種類のファイルに格納されます。どのファイルに対して書き込みを行うかによって、次回のエクスポート時にその変更が保持されるかどうかが決まります。

| 種類 | 例 | 一行目 | 著者 | CLIでの使用は安全ですか？ |
|---|---|---|---|---|
| 生成されたレイヤー | `components/<page>/layers/bg.lua` | `-- $weight=4` | PSDからのエクスポート機能 | **いいえ** — エクスポートのたびに書き換えられます。ファイル内の種類は、画像の場合は `kind`/`type`、シェイプの場合は `shapedWith` となります。 |
| レイヤープロパティの上書き | `components/<page>/layers/bg_properties.lua` | `local parent,root, M = newModule(...)` | 手動で作成。プラグインおよびエディタによって読み込まれます。 | **はい** — エクスポーターには `_properties` が一切記載されていません（`kwik5-exporter` 内で 0 件であることを確認済み） |
| クラスファイル | `components/<page>/layers/bg_button.lua` | `local parent,root, M = newModule(...)` | 手動で作成したもの、またはコピーしたもの； `M.class = "button"` | **はい** — クラスは振る舞いであり、エクスポートされたジオメトリではありません |
| ページのシーン | `<page>.lua` | `local sceneName = ...` | エクスポート / エディター | 不明 — いいえと仮定 |
| ブックのシーン一覧 | `index.lua` | `local scenes = {` | `create_book` エディタ | マージのみ |

**レイヤーのプロパティは `<layer>_properties.lua` に書き込まれ、生成されたレイヤーには書き込まれません。** プラグインは生成されたレイヤーを `M.layerMod` として読み込み（これにより `_properties` サフィックスが削除されます）、その後 `M:init` がオーバーライドをコピーします。

```lua
for k, v in pairs(self.properties) do
  if v ~= nil and v ~= "" then
    layerMod[k] = v
  end
end
```

CLIでの編集内容は次回のエクスポート時にも保持され、Kwik editorはすでに同じファイルを読み込んでいます。実際の例では、`blendMode, height, width, kind, name, type, x, y, alpha, align, randXStart/End, randYStart/End, xScale, yScale, rotation, layerAsBg, isSharedAsset, infinity`（およびテキストプロパティ）が上書きされます。

> **そのマージルールも罠です。** `nil` または `""` のオーバーライドは無視されます。空の文字列は「オーバーライドしない」ことを意味しており、「空に設定する」という意味ではありません。そのため、`--unset <key>` が `nil` を書き込みますが、空の文字列を設定する方法はありません。

クラスのプロパティは `<layer>_<class>.lua` に格納されます。そこにある `M.properties` には、実際のサンプルから取得した `type, target, autoPlay, delay, duration, loop, reverse, resetAtEnd, easing, …`（`M.class = "linear"` 内）や `M.layerOptions = { referencePoint, deltaX, deltaY }` といった、振る舞いのパラメータが保持されます。

有効なクラス名は、プラグインのレイヤー実装です：

```text
animation base button canvas counter drag dynamictext filter image image_comic
image_infinity map mask multiplier parallax particles physicsBody physicsCollision
physicsForce pinch scroll shake shape spin spritesheet swipe sync text textinput
vector video video_png web
```

## 値の設定

```bash
$K layer set star bg --pages page1 width=333 alpha=0.5 autoPlay=true
$K layer set star bg --pages page1 name="my star"
$K layer set bg bg --pages page1 --unset rotation
$K layer set hat linear --pages page2 --class linear duration=800
```

### `--props-file`

**`--props-file <path>`（別名 `--props`）は、長いリストや再利用するリストをファイルから読み込みます**。最初の空白以外の文字によって、以下の2つの形式から選択できます。

- **JSONオブジェクト** — ネストされたキーはドット形式にフラット化されます。そのため、`{ "layerOptions": { "deltaX": 40 } }` は `layerOptions.deltaX=40` になります。

  ```json
  { "width": 333, "alpha": 0.5, "autoPlay": true, "name": "my star" }
  ```

- **`key=value` 行** — `#` 個のコメントおよび空行は無視されます：

  ```text
  # my star
  width=333
  alpha=0.5
  autoPlay=true
  name=my star
  ```

優先順位：ファイルは位置引数よりも**先に**読み込まれるため、コマンドラインで明示的に指定された `key=value`（または `--unset`）は、ファイル内の同じキーよりも優先されます。ファイル内で同じキーが2回記述された場合は、最後の値が保持されます。ファイルが存在しない、または読み取れない場合は終了コード 3 となります。また、「`key=value`」ではない行がある場合も、その行の名前とともに終了コード 3 で終了します。

### 値の入力

値は型指定されているため、`alpha=1` は数値に、`name=bg` は文字列になります。

| 入力 | 解析結果： |
|---|---|
| `123`, `1.5` | 番号 |
| `true`, `false` | 論理値 |
| `nil` | 翻訳対象のテキストを入力してください。 |
| `key="quoted"` | 文字列（引用符を使用） |
| その他 | 文字列 |

JSON propsファイルでは、型はJSONそのものから定義されます。文字列は引用符で囲まれ、数値と真偽値は引用符なしでレンダリングされます。

`--json` はすべての値の解析済みタイプをレポートするため、呼び出し側で各値がどのように変換されたかを確認できます。

### その他のオプション

編集は**テキストベースで最小限**です。対象のテーブルを特定し、その中の `key = value` 行が存在する場合は置換、存在しない場合は挿入を行います。コメント、順序、およびフォーマットは保持されるため、差分（diff）の確認が可能です。これは、スクリプトの `sed` と同じ、適切に設計された設計思想に基づいています。

両方のクラスファイル形式が検出されました。アニメーションテンプレートの `M.properties = {` と、フィルターテンプレートのネストされた `local M = { properties = { … } }` です。コメント行の後に続くキー（プラグインのデフォルトでは `easing`、`deltaX` ... の前にコメントブロックが含まれています）についても、末尾に追加されるのではなく、元の位置で置換されます。

- **ドット区切りでネストされたキーを使用します**: `layerOptions.deltaX=40`, `infinity.enabled=true`.
- **`--unset <key>`** は `nil` を書き込みます。これは、プラグインが「オーバーライドなし」として読み取る値です。この操作は繰り返し可能です。
- キーごとに、出力は `updated`、`added`、`unchanged`、または `removed` となります。`--dry-run` を指定すると、すべてが出力され、何も書き込まれません。
- **`set`は推測せず、エラーを返します**: 対象のテーブルが見つからない場合は、終了コード3で停止し、ファイル名と探したテーブル名を通知します。その後、そのファイルを直接編集してください。
- ブックと`--pages`の解像度は、他の場所と同様に機能します。

## 入れ子になったレイヤー

レイヤー名はパス形式である場合があります。`kwik layer set readMe/en duration=250`は`components/<page>/layers/readMe/en_properties.lua`を書き込みます。それ以外の要素（タイピング、`--props-file`、`--unset`、および拒否ルール）に変更はありません。親の`_properties`ファイルが書き込まれることはありません。なぜなら、親には独自のプロパティが存在しないためです。詳細は[Nested layers]({{% relref "/kwik_CLI/nested_layers" %}})を参照してください。

## 次へ

- [入れ子になったレイヤー]({{% relref "/kwik_CLI/nested_layers" %}}) — `parent/child` アドレス指定
- [レイヤーの追加]({{% relref "/kwik_CLI/layer_add" %}}) — レイヤーの種類、テンプレート、配置、およびダミー画像について
- [削除]({{% relref "/kwik_CLI/remove" %}}) — `layer remove`, `page remove`, `book remove`
- [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}}) — エラーコード

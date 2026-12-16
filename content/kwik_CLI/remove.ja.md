---
title: "要素の削除"
chapter: true
weight: 10
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 45aefa0e9567ebfe
translated_at: "2026-12-16"
---

```text
kwik layer remove <layer> [<book>] --pages <pages> [--class <name>] [--images]   done
kwik page remove <page>…                                                        spec'd
kwik book remove <book>                                                         spec'd
```

エイリアス: `delete` → `remove`

`layer remove` が実装されています。`page remove` と `book remove` は指定されていますが、まだコードは記述されていません。

## すべての削除に適用されるルール

- ファイルおよびシーンのエントリごとに、削除される内容を正確に報告し、`--dry-run` で終了してください。
- **シーンとインデックス全体で「全か無か」の処理を行います。** `<page>.lua` または `index.lua` の更新ができない場合は、何も削除されません。削除されたページが `index.lua` に名前として残ってしまうことは、更新を拒否するよりも問題であるためです。
- **`.bak` ファイルは生成されません。** エディタ独自の `delete_pages` は `index.lua.bak` を書き込み、ページ名の変更によって `main.lua.bak` が残りますが、CLI は Undo（元に戻す）に git を使用するため、不要なアーティファクトは残りません。
- ターゲットが存在しない場合は、代わりに存在するものを表示して終了コード3で終了します。

## `kwik layer remove`

```bash
$K layer remove star --book bg --pages page1
$K layer remove hat --pages page2 --class linear     # just one class
$K layer remove star --pages page1 --images          # also delete the asset
$K layer remove star --pages page1 --dry-run --json
```

`layer remove`を実行すると、`<layer>.lua`、`<layer>_properties.lua`、およびすべての`<layer>_<class>.lua`が削除され、各ページのシーンからそのレイヤーのエントリが削除されます。

- **`--class <name>`を使用すると**、対象のクラスファイルとその名前が`class={ … }`リストから絞り込まれます。リストが空になると`class={ … }`の句は完全に削除され、エントリは`{ }`の状態に戻ります。レイヤー自体はそのまま保持されます。
- 画像を共有したり、再生成にコストがかかったりする場合があるため、**デフォルトではアセットは保持されます**。`--images` は `assets/images/<page>/<layer>.{png,jpg}` およびその `@2x` / `@4x` バリアントも削除します。
- 不明なレイヤー「exit 3」が存在しています。
- `--dry-run`によって削除されることはありません。

## `kwik page remove` (未実装)

`index.lua`から`<page>.lua`、`components/<page>/`、`commands/<page>/`、`models/<page>/`、`assets/images/<page>/`、およびページの名称を削除するように指定されました。

## `kwik book remove` (未実装)

**エディタ自体の `delete_book` を反映した保守的な動作で、削除は一切行いません**：`Solar2D/main.lua` の参照先をブックから変更し、ディレクトリを表示します。

`--force`がなければ、何も削除されません。`--force`は`App/<book>`を削除しますが、それが唯一のブックである場合は削除を拒否します。

## 入れ子になったレイヤー

`remove readMe/en`は**子**のファイルを削除して親のリストから取り除きます。これにより、親とその他の子要素はそのまま残ります。一方、`remove readMe`は親のエントリと`layers/readMe/`の下にある**すべての**ファイル（子ファイル、それらのクラス、および`index.lua`スタブ）を削除します。これは、サブツリー全体が削除されるためです。詳細は[Nested layers]({{% relref "/kwik_CLI/nested_layers" %}})を参照してください。

## リスクの軽減につながります

ここで kwik-CLI が書き出す内容は、すべてエクスポート機能や Kwik editor も書き出すものと同じです。エディタの保存パスはコンポーネントファイルをレンダリングして `util.saveIndex(book, page, props.layer, props.class, model)` を呼び出し、エクスポート機能は生成されたレイヤーのジオメトリを管理します。

So **a CLI edit to a scene's `class={ … }` list, or to `index.lua`, may be overwritten by the next export or editor save.** The verified exception is `_properties.lua`, which is exactly why `set` writes it. The durable half of layer editing is [`kwik layer set`]({{% relref "/kwik_CLI/props" %}}); the class attach/detach and the `remove` commands carry the stated risk, and say so in their output rather than pretending otherwise.

## 次へ

- [レイヤーのプロパティ]({{% relref "/kwik_CLI/props" %}})
- [レイヤーの追加]({{% relref "/kwik_CLI/layer_add" %}})
- [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}})

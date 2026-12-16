---
title: エディタの選択
weight: 24
summary: "実行中のエディタ内の特定の要素（レイヤー、アセット、アクション、またはアクション内の1つのactionCommand）を選択して、スクリーンショットを撮影できる状態でパネルを開きます。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 2036e047b48dde87
translated_at: "2026-12-16"
---

`kwik editor select` は**実行中のエディタ内のテーブルの1行**を対象とし、その行独自のセレクションハンドラーを駆動します。これにより、手動でクリックすることなく、データが入力されたパネルのスクリーンショットを撮影できます。

```bash
kwik editor select --layer background            # a layer row (the default)
kwik editor select --class canvas                # the layer row whose component class is canvas
kwik editor select --asset button-atlas          # an asset row
kwik editor select --action autoPlay             # an action row in the action list
kwik editor select --action autoPlay --index 1   # the first actionCommand of that action
kwik editor select --action autoPlay --edit      # the Edit button, for that action
```

エディタは、HTTPサーバーを — `env.props.httpServer = true` または `kwik run --http-server` で実行している必要があります。サーバーが起動していない場合、すべての行は **exit 4** を返し、その旨が表示されます。

## 住所フィールド

| フラグ | アドレス | それが解決するテーブル |
|---|---|---|
| `--layer <path>` | 1つのレイヤー、入れ子にする場合は `parent/child` | `layerTable` |
| `--class <name>` | コンポーネントクラスが `<name>` であるレイヤーの行。`--layer` の場合は、その行をフィルタリングします。 | `layerTable` |
| `--asset <name>` | アセット | `assetTable` |
| `--action <name>` | 現在のページの操作 | `actionTable` |
| `--action <name> --index <n>` | そのアクションの*n*番目のactionCommand（1から始まるインデックス） | `actionCommandTable` |
| `--table <name>` | 2つのアドレスが指定されている場合はそのテーブルを選択し、そうでない場合は以下の編集サーフェスから1つを指定します。 | 提供されているすべてのテーブル |

行が存在しない場合は **miss, exit 3** となり、メッセージには検索された名前が表示されます。末尾を越えた `--index` は、その actionCommand が保持している action の数を報告します。

## アクションパネルにある2つの編集サーフェス

`commandView`はコマンドクラスのパレット、`commandbox`はクラスごとの入力ボックスです。どちらも**コマンドクラス**（`page.autoPlay`）を受け取ります。これは、コンポーネントクラスが`layerTable`に対して使用する`--class`とは異なるため、ここで`--table`が必要になります。

```bash
kwik editor select --table commandView --class page.autoPlay
kwik editor select --table commandbox  --class page.autoPlay --index 1
```

`--index`は`commandbox`専用です。`commandView`を使用すると使用エラーが発生します。`--new`は、作成フロー内であることを記録します。

> **これら2つはカタログのデフォルト値を示すものであり、コマンドが実際に保存している内容ではありません。** 両者は `isNew = true` を伴って `selectActionCommand` をディスパッチするため、公開されるプロパティは `resources/template/commands/model.lua` に由来します。既存のコマンドをドキュメント化する場合は、上記の `--action <name> --index <n>` を使用してください。これにより、アクションに保存されているモデルがデコードされます。これら2つの内容は一致しない場合があります。例えば、`page.autoPlay` はカタログで宣言されていない `delay`、`duration`、`effect` を保存していますが、カタログの `time` はどこからも読み込まれません。

## アクションの開始

`--edit`は、アクションリストの**Edit**ボタンを人間がクリックした操作に相当します。これ自体は独立した行を持っておらず、ハンドラーが選択されたアクションに対して`editor.action.selectAction`をディスパッチするため、呼び出し側はそのアクションの名前を指定します。

```bash
kwik editor select --action autoPlay --edit
```

完了すると、保存されたモデルでアクションエディタが開き、続いて `--action autoPlay --index 1` が1つのコマンドのプロパティを公開します。

## 終了コード

| コード | 意味 |
|---|---|
| 0 | 行が選択されました。パネルに表示されます。 |
| 1 | 使用方法 — 指定されたアドレスが見つからないか、矛盾しているか、あるいは指定されたテーブルが受け付けないフラグです |
| 3 | エラー：指定されたレイヤー、クラス、アセット、アクション、またはインデックスが見つかりません |
| 4 | サーバーが存在しないか、またはインストールされているプラグインによってテーブルが提供されていません。 |

## スクリーンショットを撮影しています

`select` はエディタを変更するものであり、キャプチャするものではありません。エンドポイントのスクリーンショット用ルートを使用するか、ウィンドウをキャプチャしてください。

```bash
screencapture -x -o -l <windowid> panel.png
```

シミュレーターを終了する際は、`pkill` ではなく `osascript -e 'tell application "Corona Simulator" to quit'` を使用してください。シミュレーターが強制終了されると、次回の起動時に macOS の「予期せず終了しました。ウィンドウを再度開きますか？」というダイアログが表示され、それ以降の起動のたびに動作が停滞する原因となります。

---
title: "入れ子になったレイヤー"
chapter: true
weight: 6
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5d6f711fd5a3eed5
translated_at: "2026-12-16"
---

> **ステータス：実装済み。** SPEC.md §26、リファレンスブックの `interaction/button` ページに基づき設計。

ブックによってはレイヤーをグループ化している場合があります。エクスポート時やエディタ上では、あるレイヤーを別のレイヤーの**中**に配置することが可能です。例えば、リファレンスの `interaction/button` ページには、`en`、`ja`、`pt`、`sp` を保持する `readMe` の親レイヤーが存在します。ランタイムでは、子レイヤーをその**フルパス**（`readMe/en`）で指定します。

このCLIはそれらのレイヤーの読み込み、作成、編集を行います。また、他のすべてのコマンドが依存しているフラットな動作もそのまま維持されます。

## シーンの形状

どちらのシェイプも、`{ name = { … } }`個のエントリを持つリストとして保持されます。**flat** エントリの値は、そのクラス句です。

```lua
{ rect_0 = { class= { "blink" } } }
```

**親**エントリの値は**子リスト**になります。各子要素は、一段階下のフラットな構文で記述します。

```lua
{ readMe = {
    { en = { class= { "button" } } },
    { ja = { class= { "button" } } },
  }
}
```

CLIではインラインで書き込まれますが、エディタでは同じ内容が複数行にわたって書き込まれます。親要素自身の `classes` は空の状態です。つまり、子要素を持つ親要素には、それ自体のクラスは存在しません。

## アドレス指定

ネストされたレイヤーは、その**パス** `parent/child` で指定されます：

```bash
$K layer set readMe/en duration=250 --book interaction --pages button
$K layer get readMe/en --book interaction --pages button
$K layer diff readMe/en --against <reference> --book interaction --pages button
$K layer remove readMe/en --book interaction --pages button
```

子要素の名前のみ（`en`）では**受理されません**。クラスの`target`と同様に、パスそのものが識別子となります。`kwik layer`（リスト）は、親要素の後に各子要素の`parent/child`を表示します。

## ファイルレイアウト

子要素のファイルは、**basename**の名前を持つ親ディレクトリ内に保存されます。

```text
components/<page>/layers/<parent>/<child>.lua
components/<page>/layers/<parent>/<child>_properties.lua
components/<page>/layers/<parent>/<child>_<class>.lua
components/<page>/layers/<parent>/index.lua      the parent directory's module stub
```

パスの構成はそのまま反映されます。`<layers dir>/<name><suffix>`を構築するすべての場所で`parent/child`が受け取られ、`/`がディレクトリの境界となります。画像アセット（`assets/images/<page>/<parent>/<child>.png`）や、`path`クラスのカーブファイルも同様です。

## `layer add --parent`

```text
kwik layer add <child> --parent <parent> [--shape … | --image …] [--class …] [--force] …
```

- 親要素がすでにシーン内に存在している必要があります。親要素が見つからない場合は、エラーコード 3 が返されます。
- `<child>` はプレーンなレイヤー名（`/` は含みません）。パスは親のパスに子のパスを加えたものになります。
- レンダリングされたレイヤーとクラスファイルは、レイヤー名として**フルパス**を使用するため、リファレンスの形状が正確に再現されます。つまり、クラスの `properties.target = "readMe/en"` とその `name = "readMe/en_<class>"` がそのまま再現されます。
- プラグイン独自のテンプレートから `index.lua` を使用して新しい親ディレクトリを作成します。既存のディレクトリはそのまま保持されます。
- 2つ目の子要素を追加すると、親要素の既存の子要素リストに追加されます。それ以外の親要素のデータには影響しません。

## 設定 / 取得 / 差分 / 削除

- **`set readMe/en key=value`** は `components/<page>/layers/readMe/en_properties.lua` を書き込み（新規作成）するか、または `--class` を使用してクラスファイルの `M.properties` を書き込みます。パスが構成されるだけで、それ以外の変更は行われません。
- **`get` / `diff readMe/en`** は、子要素のコード、`_properties`、およびクラスファイルをカバーし、`diff` を用いて `--against <project>` と比較します。`--summary` は、子要素のクラス `M.properties` / `M.actions` を、フラットなレイヤーのように読み取ります。
- **`remove readMe/en`**を実行すると、子要素のファイルが削除され、親要素のリストから除外されます。親要素とその他の子要素はそのまま保持され、`index.lua`のスタブのみが残ります。
- **`remove readMe`** は、親のエントリと `layers/readMe/` 配下の**すべての**ファイル（子ファイル、そのクラス、および `index.lua`）を削除します。これは、サブツリー全体が削除されるためです。

親となる `_properties` ファイルは書き込まれません。親には独自のプロパティが存在しないためです。

## エラー

§13の分類（変更なし）:

- **1** 件の使用 — `--parent` に親が存在しません。不適切な子要素名です。
- **3** つの競合が発生しました — 親要素が存在しない、子要素が `--force` なしの状態で既にシーン内に存在している、CLI が読み取れないシーンである、あるいは子要素が存在しないといった状況です。

すべての編集は、**選択したページ全体に対して一括で適用されます**。

## 知っておくべきルール

- **`index.lua` が必要になる場合があります。** リファレンスでは、各ネストされたディレクトリに（ランタイムがロードする何もしないモジュールスタブとして）1つずつ含まれています。そのため、CLI はディレクトリを最初に作成する際、プラグインのテンプレートからこれを書き込みます。ネストされたレイヤーを*読み取る*ためにこれが必要になることはありません。
- **親ノードはグループ化ノードです。** リファレンスの `readMe` にはコードファイルが存在しません。`layer add <parent>` は通常の `<parent>.lua` も書き出すため、Kwik-CLI で作成された親は、子リストを保持する通常のレイヤーとして機能します。ファイルを持たないコンテナ（リファレンスの正確な形状）は、読み込み時や編集時には受け入れられますが、`layer add` にはそれを生成するためのフラグはありません。
- **`layer add --parent` はトップレベルの親要素のみを受け付けます。** パーサーと `find` は、任意の深さのチャイルドリストを `a/b/c` として受け付けるため、より深い階層のツリーは**読み取りと編集**は可能ですが、新規作成はできません。

## 次へ

- [レイヤーの追加]({{% relref "/kwik_CLI/layer_add" %}}) — 平面的なケースと `--parent` のフラグ
- [Layer properties]({{% relref "/kwik_CLI/props" %}}) — `set`による執筆
- [削除について]({{% relref "/kwik_CLI/remove" %}}) — 削除ルール

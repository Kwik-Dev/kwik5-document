---
title: "ブックとページ"
chapter: true
weight: 5
translation: machine
translated_model: gemma4:26b-mlx
source_hash: d1650d7b8af6a945
translated_at: "2026-12-16"
---

`kwik book`と`kwik page`は、従来の`create_book.command`および`create_book_class.command`のランチャーに代わるものです。シェルスクリプトやプラットフォームごとの差異は排除されており、**コードのみ**を提供します。PSD、画像、オーディオ、ビデオなどのアセットは含まれていません。アセットは、ユーザー自身（またはコーディングエージェント）がコピーして使用してください。

```bash
$K book                            # list the project's books
$K book MyBook                     # …with its pages, flagging any mismatch with index.lua
$K book new MyBook page1 page2     # a book skeleton + two pages (default layer: bg)
$K page MyBook                     # list one book's pages
$K page add MyBook page3           # add a page to an existing book
$K page add MyBook page4 --layer layers/rect_0.lua --class particles
```

このドメインには、3つの名詞（**book**、**page**、**layer**）と1つの修飾語があります。各レイヤーには**class**が設定される場合があり、これはバリアントファイル `<layer>_<class>.lua` と、生成されたシーン内の `class = { "…" }` エントリで構成されます。

スクリプトを実行すると、それらは一貫性のないフラグを多用した2つのコマンドに集約されてしまいます。一方、Kwik Exporterでは名詞が分離されているため、レイヤーやクラスのフラグがオプションであっても、`create_book`と`create_book_class`は*同じコマンド*として扱われます。

```text
kwik book                          list the project's books
kwik book new <book> [<page>…]     create a book, optionally with its first pages

kwik page [<book>]                 list a book's pages
kwik page add [<book>] [<page>…]   add pages, optionally with a layer and classes
```

| スクリプト | CLI |
|---|---|
| `create_book.command [dst] [book] [pages…]` | `kwik book new <book> <page>…` |
| `create_book_class.command --book --pages --src --class` | `kwik page add <book> <page>… --layer <file> --class <name>` |

**なぜ `kwik book page add` ではなく `kwik page add` なのか。** ブックはすでに `--book` によって選択（または解決）されているため、コマンドパスに `book` レベルを含めても、`--book` には存在しない情報を運ぶことになります。プロジェクトこそが唯一の真のコンテナです。また、フラットな名詞にすることでスクリプトとの整合性が取れ、プロジェクトの既存の考え方（`App/<book>/<page>.lua`、`env.page`）とも一致し、将来的な `kwik layer` のための余地を残すことができます。

- bare `kwik book` および bare `kwik page` **list** は、`git branch` / `git remote` を反映しています。作成は常に明示的な動詞（`new`、`add`）で行われるため、タイポによってディレクトリが静かに作成されることはありません。`kwik page MyBook page1` の打ち間違いは、`kwik page add` を指す使用上のエラーとなります。`kwik page list` は、bare 形式の明示的なエイリアスとして受け入れられます。
- `book new`はブックとその最初のページを作成します。`page add`はブックにページを追加します。ブックが存在しない場合は、新しく作成されます。
- リスティング機能は、検索の容易化とエージェントへの通知のために存在します。ディスク上の内容と `index.lua` 名を報告するため、呼び出し側が Lua 自体を解析する必要はありません。
- エイリアス: `book create` → `book new`

## 作成されるもの

`book new`は、Kwikエディタ独自の`create_book`と同じブックレベルのスケルトンを作成します。

```text
assets/audios/{long,short,sync/{en,jp}}
assets/fonts
assets/images
assets/particles
assets/sprites
assets/thumbnails
assets/videos
assets/www
commands/
components/
models/
```

各ページに含まれる内容：

```text
components/<page>/audios/{long,short,sync}
components/<page>/groups
components/<page>/layers
components/<page>/page
components/<page>/timers
components/<page>/variables
components/<page>/joints
assets/images/<page>/
commands/<page>/
models/<page>/
<page>.lua
components/<page>/layers/bg.lua      # the default layer
```

`index.lua`は常に**マージ**され、置換されることはありません。新しいページは順番に追加され、既存のページはそのまま保持されます。パーサーが読み取れない手書きの`index.lua`は、推測するのではなく拒否（exit 3）されます。`--force-index`は、既存のデータを破壊しながら再生成します。

> 生成されるファイルは**スクリプトの出力と完全に一致（バイト単位で同一）**しているため、CLIで作成したプロジェクト構成は、エディタスクリプトによって作成したものと区別がつきません。

## ページ一覧

`<pages>`は、カンマ、空白、繰り返しの`--pages`、および単独の positional 引数を受け付けます。`--pages a,b`、`--pages "a b"`、`a b c`はいずれも同じリストを意味します。重複は削除されますが、順序は保持されます。ページが全く存在しない場合は、`page1`が使用されます（スクリプトの互換性のため）。

ブック名が指定されていない場合の**ブック解像度**：`Solar2D/App/` の直下にある単一のディレクトリを `--book` から `env.book` へと `Solar2D/main.lua` で検索し、候補の一覧を表示して終了コード 3 で終了します。

`--dst`は存在しません。他のコマンドと同様にプロジェクトはマニフェストから取得されるため、CLIはすでに`<project>/Solar2D`を把握しています。

## レイヤーとクラス

1ページの `layers` エントリには2つの形状があります：

- **no `--layer`** — デフォルトのレイヤー：埋め込まれた `background` テンプレート (`kwik script which background`) を `components/<page>/layers/background.lua` に書き込み、`layers = { { background={} } }` (`create_book` パリティ) を出力します。さらに、最小限のスケルトンのみを作成する場合は `--no-layer` を使用してください。
- **`--layer <file.lua>`** — これを `components/<page>/layers/<layer>.lua` にコピーします。ここで `<layer>` は `.lua` を除いたファイル名であり、`layers = { { <layer> = {} } }`（クラスなし）または `layers = { { <layer> = { class = { "a", "b" } } } }`（クラスあり）が出力されます。

`--layer`は絶対パスとして、そうでなければプロジェクトのルート、それもなければ`<project>/Solar2D`（スクリプトの作業ディレクトリ）を基準として解決されます。一致したパスが表示されるため、曖昧さはありません。`--src`は`--layer`のエイリアスとして受け付けられます。

`--class`は、カンマ区切りで繰り返し指定できます。スクリプトは単一のクラスのみをサポートしているため、これは厳密なスーパーセットとなります。各`c`に対して、兄弟要素である`<file-dir>/<layer>_c.lua`が存在する必要があります。これは`components/<page>/layers/<layer>_c.lua`にコピーされます。兄弟要素が見つからない場合は、不完全なページを作成する代わりに、期待される正確なパスを表示して終了コード3で終了します。また、`--layer`がない状態の`--class`は、終了コード1で終了します。

クラスファイル内の置換：スクリプトにはプロジェクト固有の書き換えがハードコードされており、以下のような簡潔な明示的テーブルとして定義されています。

- デフォルト: `emitter_gemini.lua` → `<page>.json` (両方のスクリプトとのパリティ)。そのテキストが存在する場合にのみ適用され、出力時に名前が指定されます。
- `--replace <from>=<to>`はエントリの追加または上書きを行い、`<to>`内の`{page}`はページ名へと展開されます。そのため、デフォルトでは`--replace emitter_gemini.lua={page}.json`と同等になります。
- レイヤーに置換が一切不要な場合は、`--no-replace`を有効にすることで置換機能を完全に無効化できます。

## フラグ

```text
book new   <book> [<page>…]     page add   [<book>] [<page>…]
  --pages <a,b>   --layer <file.lua>   --src <file.lua>
  --class <a,b>   --no-layer           --replace <from>=<to>
  --no-replace    --force              --force-index
  --select        --dry-run            --json    --project <path>
```

- **`--select`** は、`Solar2D/main.lua` 内の `env.book`（および `env.page`）を更新することで、作成された内容をシミュレーターに反映させます。これは追跡対象のファイルを編集するため、オプトイン形式となりますが、べき等性は保たれています。
- **`--force`** は既存のページのファイルを上書きします。`index.lua` や `assets/model.lua` には一切影響を与えません。これを使用しない場合、既存のページは報告された上でスキップされます。

## 既知のリスク

CLIを使用してシーンの`class={ … }`リストや`index.lua`を編集した場合、次回のエクスポートやエディタでの保存によって上書きされる可能性があります。ここにCLIが書き込む内容はすべて、エクスポート機能やKwikエディタも書き込むものですが、唯一の例外として、エクスポート機能が一切書き換えない`<layer>_properties.lua`があります。

## 後からレイヤーを追加できます

`page add` は、ページとその最初のレイヤーを設定します。既存のページにレイヤーを追加するには [`kwik layer add`]({{% relref "/kwik_CLI/layer_add" %}}) を使用してください。これは `--layer` / `--class` と同じセマンティクスを持ち、新しいレイヤーがシェイプか画像かを自動的に判別します。

同様に、`--command`はシーン内のコマンド**名**を記録し、[`kwik command`]({{% relref "/kwik_CLI/command_actions" %}})によって後からそれらの背後にあるコードの追加、編集、削除を行うことができます。

## 次へ

- [レイヤーの追加]({{% relref "/kwik_CLI/layer_add" %}})
- [コマンドアクション]({{% relref "/kwik_CLI/command_actions" %}})
- [プロジェクトの実行]({{% relref "/kwik_CLI/run" %}})
- [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}})

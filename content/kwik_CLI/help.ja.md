---
title: "構文ヘルプ"
chapter: true
weight: 16
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 2f5d713aeec28695
translated_at: "2026-12-16"
---

> **ステータス：実装済み** `kwik help [topic]` (SPEC.md §24)

その目的は、AIコーディングエージェントやユーザーが、プラグインのソースコードを読み込むことなく、Luaテーブルやコマンドアクションの**正確な**構文を学習できるようにすることです。プラグインには両方が既に含まれているため、CLIは新しいコピーを作成するのではなく、既存の情報を公開します。

```text
kwik help                                  the static usage page
kwik help commands [--json]                every class.verb with its params and defaults
kwik help command <class.verb> [--json]    one action: params, defaults, the JSON form
kwik help classes [--json]                 every class the plugin ships, with its group
kwik help class <name> [--json]            one class: the Lua table it generates
```

エイリアス: `help actions` → `commands`, `help action` → `command`.

```bash
$K help                        # the usage page (works today)
$K help commands               # every class.verb with its parameter defaults
$K help command animation.play # one action: params, defaults, the JSON form
$K help classes                # every class the plugin ships, with its group
$K help class linear           # the Lua table a `layer add --class linear` writes
```

## 構文の由来

すべてプロジェクトの `Solar2D/lua_modules/kwiksher/resources/template/` の下にあります：

| 構文 | ファイル | シェイプ |
|---|---|---|
| **アクションカタログ** | `commands/model.lua` → `M.commands` | `{ class = { verb = { param = default } } }` |
| レンダリングテンプレート | `commands/pageX/actionX.lua` | `{{#class}}{{#verb}}` に基づく Mustache ボディ — 文法ソースではなく、レンダラーです |
| **クラスのデフォルト設定** | `components/pageX/<group>/defaults/<class>.lua` | Luaのテーブルリテラル (`name`, `properties`, `actions`, `from`/`to`, …) |
| エフェクトパラメータ | `components/pageX/<group>/defaults/filters.json` | パラメータテーブル：フィルター/コンポジット/ジェネレーターのテンプレートをフラット化します |

**`commands/model.lua`における`M.commands`は、CLIのアクションカタログです。** これはエディタ独自のアクションコマンドビルダーが読み取るテーブルであり、その動詞とパラメータ名は、`actionX.lua`の`{{#…}}`セクションおよびランタイムの`AC.*`ヘルパーと一致しています。つまり、実際にレンダリングされるカタログとなります。

**構文解析のための `actionX.lua` は拒否されました。** これは Mustache *レンダラー*です。置換は位置指定かつクォートなしで行われ、いくつかのセクションはコメントアウトされており、デフォルト値も保持していません。カタログはデータであり、すべてのパラメータのデフォルト値が既に含まれています。ヘルプが出力すべき内容は、まさにそれです。

> このプラグインの `kwik/editor/action/_model.lua` は**異なる**カタログです。これは、このカタログではなくエディターのアクション-*table* UI を指しています。両者の間には、実行時のデータとの不一致が生じています。この CLI が従うのは `commands/model.lua` です。

## ルール

- **Bare `kwik help` stays project-free** (現在の静的なページと同様)。すべての構文トピックは、他の名詞（`--project <path>`や現在のディレクトリなど）と同様にプロジェクトを解決します。読み取り可能なプラグインツリーがない場合、`kwik update`のヒントと共に終了コード3で終了します。
- **カタログ用のリーダー。** `commands` / `command` load `commands/model.lua` through the same code `command add --actions` validates with — so help cannot describe a verb validation would reject.
- **`class`は`layer add --class`の書き込み内容を表示します。** 同一のディスカバリーおよびデフォルトローダーを再利用し、同じテーブル（エフェクトグループの`filters.json`をフラット化したもの）を出力します。
- デフォルトではテキスト形式、エージェント向けには `--json` が使用されます。テキスト形式は読みやすい表とコピー＆ペースト可能な例を提供し、`--json` はマシン形式です。

  ```json
  {"classes":[{"name":"animation","verbs":[{"name":"play","params":{"_target":""}}]}]}
  {"classes":[{"name":"linear","group":"animation","defaults":{ "…": "…" }}]}
  ```

- **ネットワーク接続も書き込みも不要です。** Helpはインストールされたプラグインを読み取るだけで、`App/`に触れることはなく、Simulatorを使用する必要もありません。処理終了時のステータスは0です。
- `commands` / `classes` は、特定のページで使用されているクラスだけでなく、カタログ全体（プラグインが提供するものすべて）をリストアップします。これは「ここには何があるか」ではなく、「何を書くことができるか」という問いに答えるためのものです。

## 次へ

- [レイヤーの追加]({{% relref "/kwik_CLI/layer_add" %}}) — `help class` クラスによる解説
- [コマンドアクション]({{% relref "/kwik_CLI/command_actions" %}}) — `help command` が説明するアクション
- [コマンド]({{% relref "/kwik_CLI/commands" %}}) — すべてのコマンド機能

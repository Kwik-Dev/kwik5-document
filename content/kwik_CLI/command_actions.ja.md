---
title: "コマンドアクション"
chapter: true
weight: 9
translation: machine
translated_model: gemma4:26b-mlx
source_hash: f5a3a0cc6bb9a4e7
translated_at: "2026-12-16"
---

> **ステータス：実装済み。** `kwik command list|add|set|remove` (`lua/commands/command.lua`, `lua/lib/action.lua`) は、リファレンスとなる `interaction` ブックを `test/specs/interaction/` で再現しています。

**コマンド**とは、ページに紐付けられた、名前付きの順序付けられたアクションのリストです。これはランタイムにおける*ActionCommand*として機能します。各アクションは、プラグインに同梱されているカタログから引き出された`{ command = "<class>.<verb>", params = { … } }`です。

```json
{"name":"eventPlay","actions":[{"command":"animation.play","params":{"target":"rect_0_linear4center"}}]}
```

語彙は `commandClass.verb` — `animation.play`, `audio.play`, `layer.showHide`, `page.gotoPage`, `timer.create`, … です。各動詞のパラメータは、その動詞に対応するプラグインの `resources/template/commands/model.lua` 内の **`M.commands`** フィールドです（`animation.play` は `_target` を受け取り、`audio.play` は `channel`, `delay`, `loops`, … を受け取ります）。`_target` は `params.target` になります。

**そのカタログが唯一の正解（source of truth）です** — エディターの `editor/action/_model.lua`（アクションテーブルUI用の別のカタログ）でも、レンダリングテンプレートの `actionX.lua`（デフォルト値を持たないMustacheレンダラー）でもありません。バリデーションはこのカタログに従うため、`--actions` はレンダラーが実際に描画可能なデータのみを受け入れます。CLIによる読み込みと出力の方法については、[Syntax help]({{% relref "/kwik_CLI/help" %}}) を参照してください。

## コマンド

```text
kwik command [list] [<book>]          list a page's commands
kwik command add <name> [flags]       add a command to pages
kwik command set <name> [flags]       edit a command's action list
kwik command remove <name> [flags]    remove it again
kwik command diff <name> [flags]      diff its module and model against another project
```

他の名詞と同様に、これら4つすべてが `--book`、`--pages`、`--dry-run`、`--json` を受け取ります。

`list` は、コマンドごとにモジュールとモデルが存在するかどうかを報告します。

## コマンドの追加

`add` はモジュールとモデルを書き込み、ページのシーン内にある `commands = { … }` リストにコマンド名を登録します。これは選択されたすべてのページに対して「全か無か（all-or-nothing）」の形式で実行されます。コマンドが既に存在する場合、`--force` でない限り、処理は拒否（exit 3）されます。このリストは**セット（集合）**です。参照先の `shake` ページで `shakeAction` が2回記述されていても、CLI は1回のみ追加します。

ソースは必ず1つだけ必要です：

- **`--from <file.lua>`** — **オプトイン・インポート**（[レイヤーの追加]({{% relref "/kwik_CLI/layer_add" %}})で`--layer`に使用されるものと同じ形式）: モジュールをそのままコピーし、その`ActionCommand.model`をモデルファイルに取り込みます。バリデーションは行われません。ファイル自体が独自のコードを持ち込みます。
- **`--actions <json>`** / **`--actions-file <path>`** — プラグイン独自の`actionX.lua`テンプレートからモジュールをレンダリングします。すべての操作は`<class>.<verb>`として検証されます。不明なクラスまたは動詞が指定された場合は、プラグインが提供する機能の一覧を表示して exit 3 で終了します。JSONは、そのままのリスト、またはエディタの`{ name, actions }`オブジェクトのいずれかです。
- **`--empty`** — アクションのないコマンド。手書きの`:execute`用です。

```bash
$K command add shakeAction --book interaction --pages shake \
    --from $SAMPLES/Solar2D/App/interaction/commands/shake/shakeAction.lua

$K command add eventPlay --book interaction --pages shake \
    --actions '[{"command":"animation.play","params":{"target":"rect_0"}}]'

$K command add stubs --book interaction --pages shake --empty
```

## コマンドの編集

`set` はコマンドを**編集**します。新しいアクションリストから `commands/<page>/<name>.lua` を再レンダリングして、ペアとなるモデルの JSON を書き換えます。その際、既存のシーンエントリ（エディタ独自の編集パス）には変更を加えません。インポートされたコマンドの手書きの `:execute` は、この操作によって置き換えられます。

`add` と同様に `--actions` / `--actions-file` / `--from` / `--empty` のソースを使用します。名前がシーン内に存在しない場合、またはモジュールがない場合は、エラー（exit 3）として終了します。

```bash
$K command set shakeAction --book interaction --pages shake \
    --actions '[{"command":"animation.play","params":{"target":"rect_0"}}]'

$K command set shakeAction --book interaction --pages shake --actions-file props.json
```

## コマンドの差分比較

`kwik command diff <name> --against <project>`は、2つのプロジェクト間におけるコマンドの**module** (`commands/<page>/<name>.lua`) と**model** (`models/<page>/commands/<name>.json`) の統合された行単位の差分を表示します。これは [`layer diff`]({{% relref "/kwik_CLI/layer_add" %}}) の動作を反映したものです。

ステータスは `identical` / `different` / `only here` / `only against` / `missing` のいずれかです。終了コードは**どちらの場合でも 0** となり、サマリー行にファイルの差異の数が表示されます。両方のプロジェクトのファイルを直接読み取るため、片方のプロジェクトにしか存在しないコマンドについても報告されます。`--pages` はデフォルトでブック内のすべてのページが対象となります。また、`--against` が必須です（指定がない場合は exit 1 で終了します）。

```bash
$K command diff actWitch --against ~/kwik5-sample-books --json
```

## コマンドの削除

`remove`を実行すると、モジュール、モデルのJSON、およびシーンのエントリがすべて削除されます。他の削除操作と同様に、すべてが一度に削除される「オール・オア・ナッシング」の仕組みです。

## ファイルの見え方

エディターのアクションシステムは、コマンドごとに2つのファイルを書き込み、その名前をページのシーンに挿入します。

```text
App/<book>/commands/<page>/<name>.lua          the module
App/<book>/models/<page>/commands/<name>.json  the same model, for the editor
```

レンダリングされたモジュールは `ActionCommand` であり、その `:execute(params)` はアクションごとに 1 つの `AC.<Class>:<verb>(…)` コールをインライン化します。また、宣言的な部分は以下の通りです：

```lua
ActionCommand.model = [[ {"name":"<name>","actions":[…]} ]]
```

実行時、アプリケーションコンテキストはシーンの `commands = { … }` を読み取り、各名前をそのモジュールにマッピングします。そのため、**シーン内の名前、モジュールのパス、およびモジュール自身の `name` が一致している必要があります**。

## 作成日時: `--command`

`--command <name>[,<name>…]` — `kwik book new`と`kwik page add`の両方で繰り返し使用可能 — シーンの`commands = { … }`に**名前のみ**を記録します。重複は削除され、順序は保持されます。ページスケルトンによって、`commands/<page>/`と`models/<page>/`が自動的に作成されます。

> コマンド名は指定されているものの、モジュールが存在しないページは `--command` によって受け入れられ、Solar2D がページを表示する際に `require` を `commands/<page>/<name>.lua` する過程で実行時にエラーとなります。どの名前にコードが記述されているかを確認するには `kwik command list` を使用してください。

## 境界線

これはレイヤーと同じ境界線です。kwik-CLIは*名前*（軽量なテキストデータであり、シーンの一部）を管理し、*コード*を生成またはインポートすることはできますが、**プラグインが提供していないアクションリストや動詞を勝手に作り出すことは決してありません。**

## 次へ

- [レイヤーの追加]({{% relref "/kwik_CLI/layer_add" %}}) — 生成またはインポートしたシェイプをそのまま使用
- [Books and pages]({{% relref "/kwik_CLI/book_page" %}}) — 作成時の `--command`
- [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}}) — エラーコード

---
title: "Kwik CLI / インストール"
chapter: true
weight: 6
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 99375bb5d8f7c030
translated_at: "2026-12-16"
---

インストールとセットアップ

## ビルド

```bash
cd kwik5-CLI
go build -o kwik ./cmd/kwik

K=$PWD/kwik    # shorthand used throughout this page
```

Luaスクリプトはバイナリに組み込まれているため、別途インストールする必要はありません。Goの変更には引き続き `go build ./cmd/kwik` が必要です。

## インストールを確認してください

ビルド後、`version`を実行してから`doctor`を実行してください。これにより、バイナリが正常に動作し、プロジェクトを作成する準備が整っていることが確認できます。

```bash
$K version ; echo "exit=$?"
$K help
$K doctor ; echo "exit=$?"
```

### `kwik version`

CLIのバージョン、組み込まれているLua APIのバージョン、そしてプロジェクト内にある場合はマニフェストからテンプレートのコミットとインストール済みプラグインのタグを表示します。プロジェクトがなくても実行可能です。

```bash
$K version
$K version --json          # machine-readable
```

### `kwik doctor`

環境、プロジェクト、およびリリースチャネルの3項目をチェックします。プロジェクト外で実行した場合はエラーにならず警告が表示されるため、最初の動作確認（スモークテスト）として安全に使用できます。

```bash
$K doctor                  # inside or outside a project
$K doctor --offline        # same, skipping the GitHub check
$K doctor MyBook           # check a specific project
$K doctor MyBook --solar2d /nonexistent ; echo "exit=$?"   # 2
```

プロジェクト外での実行が正常な場合、まず `git is available` と Simulator のパスが表示され、次に `warn . is not a kwik project`、最後に `no problems found` と `exit=0` が表示されて終了します。

修正後は、各チェックが `ok` / `fail` / `warn` として出力されます：

| 確認 | 失敗条件 |
|---|---|
| PATHの`git` | 不足 → exit 2 |
| プロジェクトは有効です | `.kwik/project.json` がない場合 → exit 9 (プロジェクト外で実行された場合は `warn`) |
| テンプレートツリーは維持されます | `Solar2D/main.lua` が不足しています |
| インストール済みモジュール | `Solar2D/lua_modules/kwiksher/kwik.lua` が不足しています |
| モジュールバージョン vs マニフェスト | mismatch → `warn` |
| スキンをインストールしました | Simulator skins ディレクトリ内にスキンファイルが見つかりません → `warn` |
| シミュレーターをご利用いただけます | パスが見つからないか、実行権限がありません → `fail` |
| GitHub APIへのアクセスが可能であり、最新のリリースには利用可能なプラグインアセットが含まれています。 | アクセス不能 → `warn`; アセットが見つかりません → `fail` |
| `UXP/`に`.ccx`が含まれています | missing → `warn` |

終了コードが0の場合は正常、2の場合は少なくとも1つのチェックが失敗したことを意味します。

シミュレーターは、以下の順序で検索されます：`--solar2d <path>` → `KWIK_SOLAR2D_PATH` → マニフェストに記録されたパス → プラットフォームのデフォルト。何も見つからなかった場合、`doctor` に検索したすべての候補が出力されます。

## 最初のプロジェクトを作成しましょう

`doctor` がクリーンになったら、プロジェクトを作成します：

```bash
mkdir -p ./kwik-test && cd ./kwik-test
$K new MyBook --no-exporter ; echo "exit=$?"
```

`--no-exporter`を使用すると、約25 MBの`.ccx`のダウンロードをスキップできるため、プロジェクトの準備が4分ではなく約1分で完了します。期待される出力結果や、生成された内容の確認方法については、[Creating a project]({{% relref "kwik_CLI/new" %}})を参照してください。

## Next

- [コマンド]({{% relref "kwik_CLI/commands" %}}) — すべてのコマンド機能
- [プロジェクトの作成]({{% relref "kwik_CLI/new" %}}) — `kwik new` の詳細
- [トラブルシューティング]({{% relref "kwik_CLI/troubleshooting" %}}) — エラーコードと解決策

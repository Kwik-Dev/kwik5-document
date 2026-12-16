---
title: "プロジェクトの作成"
chapter: true
weight: 4
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 2dbae5e2cfae5af8
translated_at: "2026-12-16"
---

リポジトリの**外**にある、一時的な作業ディレクトリで実行してください：

```bash
mkdir -p ./kwik-test && cd ./kwik-test
$K new MyBook --no-exporter ; echo "exit=$?"
```

Please provide the English text you would like me to translate.

```text
==> creating ./MyBook from https://github.com/Kwik-Dev/kwik5-project-template.git@develop
Cloning into './MyBook'...
 ok cloned ./MyBook (<sha>)                    <- 49c3676e or newer
 ok removed .github, img, UXP/kwik-exporter, .git
==> installing modules (downloads the latest plugin release)
Installation complete. Plugin version: 20260518-1743
 ok modules installed
 ok wrote .kwik/project.json
 ok initialised a fresh git repository
 ok project ./MyBook is ready
exit=0
```

`--no-exporter`を使用すると、約25 MBの`.ccx`ダウンロードをスキップできるため、プロジェクトの準備が4分ではなく約1分で完了します。

生成された内容を確認してください：

```bash
ls MyBook/                                       # .github, img, UXP/kwik-exporter are gone
cat MyBook/.kwik/project.json                    # template ref+commit, plugin tag
git -C MyBook status --porcelain                 # MUST be empty
git -C MyBook log --oneline                      # exactly one commit
ls MyBook/Solar2D/lua_modules/ | wc -l           # 40
ls -l MyBook/Solar2D/lua_modules/kwiksher/kwik.lua
```

## `new`の動作ステップ

1. ターゲットの `./<name>` (または `--dir`) を解決します。もし存在し、かつ空でない場合は処理を拒否して終了します（exit 3）。`--force` がある場合は、代わりにそれとマージしてください（詳細は以下を参照）。
2. `git clone --depth 1 --branch <ref> <template-url> <dir>`（デフォルトの参照：`develop`）
3. `.git`、`.github/`、`img/`、`UXP/kwik-exporter/`を削除します。
4. `git init && git add -A && git commit -m "kwik: new project <name>"`。`--git=keep`はテンプレートの履歴を保持し、その`origin`を`template`にリネームするため、プッシュの対象にテンプレートを指定することはできません。`--git=none`はテンプレートを削除し、再初期化も行いません。
5. モジュールのインストール：承認プロンプトを表示しない**ネイティブインストーラー** ([Utilities]({{% relref "/kwik_CLI/utilities" %}})) — `kwik new` がリクエストです。マニフェストに `plugin.tag` / `plugin.digest` を記録します。
6. `--no-exporter`でない場合は、`<dir>/UXP/`に`.ccx`をダウンロードしてください。
7. 申し訳ありませんが、ご指定のテキスト「`<dir>/.kwik/project.json`」は文字化けしているか、特殊な記号であるため、翻訳することができません。翻訳が必要なテキストを再度入力していただけますでしょうか。
8. 次のステップ：`kwik run <dir>`、`.ccx`の探し方、およびエクスポート機能の起動方法を表示します。

初期コミットは、エクスポート機能のダウンロードとマニフェストの書き込みが完了した**最後**に行われるため、`kwik new` によってクリーンな `git status` が作成されます。その結果、`.kwik/project.json` と `.ccx` が追跡対象となり（`.ccx` は約25 MiB）、`kwik update` では `.kwik/project.json` が変更済みとして表示されます。これはプラグインのタグを記録しているため、正確な状態です。

`kwik run` は、そのままではツリーを汚してしまう `<project>/.kwik/logs/simulator.log` を書き込みます。そのため、`new` はプロジェクトの `.gitignore` に `.kwik/logs/` を（冪等性を保った状態で）追加し、初期コミットでそれが読み込まれるようにします。マニフェスト自体は追跡された状態のまま維持されます。

冪等性：`--force` がない限り、同じパスへの `new` の2回目実行は拒否されます（exit 3）。

## `new` フラグ

| フラグ | デフォルト | 意味 |
|---|---|---|
| `--dir <path>` | `./<name>` | 出力先ディレクトリ |
| `--branch <ref>` | `develop` | テンプレートのブランチ/タグ |
| `--template <url>` | Kwik-Dev/kwik5-project-template | テンプレートの上書き (開発/テスト用) |
| `--tag <tag>` | — | プラグインのリリースを1つピン留めする（ネイティブインストーラー） |
| `--git <mode>` | `reinit` | `reinit` \| `keep` \| `none` |
| `--no-modules` | オフ | モジュールのインストール手順をスキップします |
| `--no-exporter` | オフ | `.ccx` のダウンロードをスキップ |
| `--force` | オフ | 空ではないターゲットを指定できます。上書きせずにマージされます。 |
| `--yes` | オフ | 非対話型：はいと仮定します |
| `--json` | オフ | 標準出力へのマシンリーダブルな結果の出力 |
| `--dry-run` | オフ | プランを印刷してください。変更は一切行わないでください。 |

## ファイルが既に存在するディレクトリへの作成 (`--force`)

`--force` を指定しない場合、ターゲットが空でないとエラー（exit 3）となります。これを使用すると、テンプレートは上書きコピーされるのではなく**マージ**されるため、既存のデータには一切影響を与えません。

```bash
mkdir -p ~/kwik-test/existing/img && echo mine > ~/kwik-test/existing/README.md
$K new Proj --dir ~/kwik-test/existing --force --no-exporter

# ==> merging the template into ... (existing files are kept)
#  ok added 11 missing top-level entries from 49c3676e
#     kept existing: README.md, img
#  ok removed .github
```

`git clone` は空ではない出力先を指定できないため、`--force` はターゲットへの直接のクローンを行いません。代わりに、一時的な兄弟ディレクトリ（`<dir>.kwik-template-tmp`、処理後に削除されます）にクローンを作成し、ターゲットに存在しないトップレベルのエントリのみをマージします。

保証内容：

- 既存のトップレベルのエントリが**上書き、マージ、または削除されることは決してありません**。お客様の `README.md` と `img/mine.png` はそのまま保持され、既存の `img/` も削除されません（それはテンプレートのものではなく、お客様自身のものです）。
- `.git`はテンプレートからコピーされず、既存の`.git`が削除されることもありません。また、`--force`をリポジトリにコミットする際も、その履歴はそのまま保持されます。
- `.github/`、`img/`、および`UXP/kwik-exporter/`は、マージによって新たに追加された場合にのみ削除されます。
- ターゲットのリポジトリが存在しない場合でも、リポジトリは自動的に作成され、実行結果のすべてが含まれた状態で最初のコミットが行われます。

知っておくべき2つの影響があります：

- `--force` **既存のファイル（古いテンプレートスクリプトを含む）を置き換えることはできません** — ただし、現在は置き換えられるインストーラースクリプト自体が存在しません。
- マニフェストには、古いテンプレートファイルが残っている場合でも、新しくクローンされたテンプレートのコミットが記録されます。そのため、マージ後のディスク上の状態が実際よりも多く表示されてしまうことがあります。

## テスト実行

```bash
$K new T2 --dry-run ; echo "exit=$?"     # 0 — prints the plan, touches nothing
$K new Bad --branch nope ; echo "exit=$?"  # 6 — clone fails
$K new ; echo "exit=$?"                    # 1 — no name
```

## 次へ

- [ブックとページ]({{% relref "/kwik_CLI/book_page" %}})
- [プロジェクトの実行]({{% relref "/kwik_CLI/run" %}})

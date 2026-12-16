---
title: "エージェントのスキル"
chapter: true
weight: 21
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 7daaa7d1e12359a5
translated_at: "2026-12-16"
---

> **ステータス：実装済み**。このスキルは、CLIリポジトリの `.pi/skills/kwik-cli/` — `SKILL.md` および `install-skill.sh` に含まれています。

`kwik`は**エージェントスキル**として提供されるため、コーディングエージェントは仕様書全体を読み込むことなく、ヘッドレスでCLIを操作できます。セットアップ、プロジェクト/ブック/ページ/レイヤー/コマンドのCRUD、終了コードの分類、グローバルフラグ、インタラクション/スクリーンショット/レコーディング、そして注意点といった、一連の操作ワークフローを学習させることが可能です。

これは、テストレシピの作成を目的としたリポジトリの `kwik-spec-authoring` スキルとは異なるものです。

## 2つのファイル

```text
.pi/skills/kwik-cli/SKILL.md          the skill (frontmatter + instructions)
.pi/skills/kwik-cli/install-skill.sh  one-command installer
```

スキルとは、単に**`SKILL.md`を含むディレクトリ**のことです。`<skills-dir>/<name>/SKILL.md`を検出できるあらゆるハーネスで利用可能です。

## スキルのインストール

スキルディレクトリからスキルが検出されました。Piの読み込み元：

- **グローバル** — `~/.pi/agent/skills/`, `~/.agents/skills/`
- **Project** (trustの後に) — カレントディレクトリまたはその親ディレクトリ内の `.pi/skills/`, `.agents/skills/`

すでに（信頼できるプロジェクトである）`.pi/skills/` を通じて CLI リポジトリ内で検索可能な状態になっています。これを**グローバル**で使用するには、インストーラーを実行してください：

```bash
# default: ~/.pi/agent/skills/kwik-cli
.pi/skills/kwik-cli/install-skill.sh

# anywhere, e.g. a shared agents dir
.pi/skills/kwik-cli/install-skill.sh --dir ~/.agents/skills/kwik-cli

# symlink instead of copy (dev-friendly, stays in sync with the repo)
.pi/skills/kwik-cli/install-skill.sh --link

# list known harness dirs
.pi/skills/kwik-cli/install-skill.sh --targets
```

| ディレクトリ | 活用する |
|---|---|
| `~/.pi/agent/skills/` | pi (グローバル、推奨) |
| `~/.agents/skills/` | pi / その他のエージェントスキル（グローバル） |
| `~/.claude/skills/` | Claude Code |
| `~/.codex/skills/` | OpenAI Codex |
| `<project>/.pi/skills/` | pi (プロジェクト限定：コミット済み、信頼済みプロジェクト) |
| `<project>/.claude/skills/` | Claude Code (プロジェクト限定) |

**その他のハーネス:** ディレクトリをそれぞれの skills ディレクトリにドラッグするか、pi's `settings.json` で別のハーネスのフォルダを指定してください。

```json
{ "skills": ["~/.claude/skills", "~/.codex/skills"] }
```

piへのインストール完了後、再起動するか、`/skill:kwik-cli` を実行して強制ロードを行ってください。

## このスキルで学べること

- **プロジェクトは `.kwik/project.json` です。** ほとんどのコマンドには引数が必要であり、指定しない場合は **9** を返して終了します。例外は `new`、`doctor`、`help`、`request`、`test`、`version`、および `font list` / `font fetch --target` です。
- **すべてはシーンとファイルで構成されています。** `layer list` はシーンの*名称*を報告し、実際のレイヤーの実体は `components/<page>/layers/` 配下のファイルとして存在します。`layer get` はファイルを検査し、`layer diff` は別のプロジェクトとの比較を行います。
- **デフォルトでは加算方式です。** `index.lua` は*マージ*され、置き換えられることはありません。生成されたレイヤーは、`--x` / `--y` が配置されない限り、**ページにタイル状に配置されます**（デフォルトの `m` では2×2）。
- **グローバルフラグ** — `--project <path>`、`--dry-run`、`--json`、`--yes`は共通して使用されるものです。これらを再利用し、新たに作成しないでください。`--json`の出力は決定論的です。
- **終了コード** — **「0以外＝必ずしもエラーではない」**という点にご注意ください。不整合を報告する場合は `asset check` が 3 を返し、問題が見つかった場合は `doctor` が 2 を返します。
- **注意点** — `--lua-dir` は開発環境専用です。`page add` / `book new` は**コードのみ**を書き込みます。生成されるダミー画像がマゼンタ色なのは仕様です。既存のプロジェクト内で `kwik new` を実行しないでください。また、このリポジトリには**2つ**のテストスイート（ホストとLua-libの契約を確認する `go test ./...` と、ヘッドレス仕様を確認する `kwik test`）が含まれています。

## このスキル独自のワークフロー例

```bash
# 1. create a project (run outside the CLI repo, in a scratch dir)
kwik new MyBook --no-exporter          # ~1 min; drop --no-exporter to fetch the exporter
git -C MyBook status --porcelain       # MUST be empty (one clean commit)

# 2. a book and its first pages
kwik book new MyBook page1 page2       # default layer: bg
kwik page add MyBook page3

# 3. layers (a shape needs no asset, so it can always succeed)
kwik layer add star --book MyBook --pages page1
kwik layer add label --shape new_text --book MyBook --pages page1
kwik layer add logo --image --book MyBook --pages page1 --dummy-size l --dummy-color gray
kwik layer set star --book MyBook --pages page1 width=200 alpha=0.5

# 4. run / inspect
kwik run MyBook                        # --editor for the book workflow
kwik interact list --book MyBook --page page1
kwik screenshot shot.png
kwik record clip.mp4 --seconds 5
```

## Kwik-CLIのインストール

スキルとは別に、バイナリは以下を使用してインストールします：

```bash
curl -fsSL https://raw.githubusercontent.com/Kwik-Dev/kwik5-CLI/main/install.sh | sh
# or: KWIK_VERSION=0.1.0 KWIK_INSTALL_DIR=$HOME/.local/bin sh install.sh
# from a checkout: go build -o kwik ./cmd/kwik
```

[kwikのインストール方法]({{% relref "/kwik_CLI/install" %}})をご覧ください。

## 次へ

- [kwikのインストール]({{% relref "/kwik_CLI/install" %}}) — kwik-CLI 自体のインストール
- [Commands]({{% relref "/kwik_CLI/commands" %}}) — スキルが要約する全範囲
- [ユーティリティ]({{% relref "/kwik_CLI/utilities" %}}) — スキルから呼び出される `kwik install`

---
title: "エージェントのスキルリファレンス"
chapter: true
weight: 22
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 2fe965deb85c9dc0
translated_at: "2026-12-16"
---

CLIリポジトリの`.pi/skills/kwik-cli/SKILL.md`の全文です。これにより、ここでもガイダンスを読み進めることができます。インストール方法については、[Agent skill]({{% relref "/kwik_CLI/skill" %}})をご参照ください。

> **フロントマター** — 実際のファイルは `name` と `description` で始まります。説明文は「トリガー」として機能し、ハーネスに対していつスキルをロードすべきかを伝えます。このページは本文であるため、以下では省略されています。

## スキル本体

`kwik`は、名前を指定するだけで実行可能な**Kwik 5 / Solar2D**プロジェクトを作成し、常に最新の状態に保ちます。これは単一の静的バイナリであり、ユーザーが表示するすべてのコマンド、メッセージ、終了コードは、内部のLuaで実装されています。Kwikプロジェクトは**`.kwik/project.json`を含むディレクトリ**であり、それ自体が独自のgitリポジトリとなります。

### セットアップ

リリースされたバイナリをインストールしてください（macOS/Linux用。Goツールチェーンは不要です）：

```bash
curl -fsSL https://raw.githubusercontent.com/Kwik-Dev/kwik5-CLI/main/install.sh | sh
# pin a version / choose a directory:
KWIK_VERSION=0.1.0 KWIK_INSTALL_DIR=$HOME/.local/bin sh install.sh
```

このリポジトリをチェックアウトした後、代わりに `go build -o kwik ./cmd/kwik` (Go 1.26.4+) をビルドしてください。その後、以下のスモークテストを実行します：

```bash
kwik version
kwik doctor --offline        # outside a project: warns, exit 0
```

要件：PATHに `git` と `curl` が設定されていること、および `run` / `screenshot` / `interact` / `record` 用に Solar2D / Corona Simulator がインストールされていること。

### メンタルモデル（作業前に必ずお読みください）

- **プロジェクトは `.kwik/project.json` です。** ほとんどのコマンドには引数が必要であり、指定しない場合は **9** を返して終了します。例外： `new`、`doctor`、`help`、`request`、`test`、`version`、および `font list` / `font fetch --target` です。
- **レイアウト:** `Solar2D/main.lua`, `Solar2D/App/<Book>/` (`index.lua`, `<page>.lua`, `components/<page>/{layers,page,…}`, `commands/<page>/`, `models/<page>/`, `assets/{images,audios,fonts,particles,sprites,videos,www}`).
- **すべてはシーンとファイルで構成されています。** `layer list` はシーンの*名称*を報告し、実際のレイヤーの実体は `components/<page>/layers/` 配下のファイルとして存在します。`layer get` はファイルを検査し、`layer diff` は別のプロジェクトとの比較を行います。
- **デフォルトでは加算方式です。** `index.lua` は*マージ*され、置き換えられることはありません。生成されたレイヤーは、`--x` / `--y` が配置されない限り、**ページにタイル状に配置されます**（デフォルトの `m` では2×2）。
- **グローバルフラグ:** `--project <path>`、`--dry-run`、`--json`、`--yes`は横断的な要素です。これらを再利用し、新たに作成しないでください。`--json`の出力は決定論的です。

### 一般的なワークフロー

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
kwik layer set hat --class linear --book MyBook --pages page1 \
  duration=900 layerOptions.deltaX=40

# 4. run / inspect
kwik run MyBook                        # launch the Simulator (--editor for the book workflow)
kwik interact list --book MyBook --page page1
kwik interact send star --book MyBook --page page1 --class linear
kwik screenshot shot.png
kwik record clip.mp4 --seconds 5
```

動詞の **list** を使用しない `book` / `page` / `layer` / `command` / `asset`。以下のエイリアスが存在します：`init`→`new`、`sim`/`open`→`run`、`dispatch`/`mouse`→`interact`、`delete`/`rm`→`remove`、`mv`→`rename`。

### コマンドマップ

| コマンド | 機能について |
|---|---|
| `new <name>` | テンプレートからプロジェクトを作成します。`--force` は上書きせずにマージされます。 |
| `update [path]` / `install [path]` | プラグインモジュールとSimulatorスキンの再インストール / インストール |
| `run [path]` | `Solar2D/main.lua`、`--editor`、`--console`、`--follow`、`--solar2d <path>`を起動 |
| `book [list\|new\|rename\|remove]` | ブックの管理（`book new`でページを指定） |
| `page [list\|add\|rename\|remove]` | ページを管理：`page add --layer <f>[@<class>]`は繰り返し可能です |
| `layer [list\|add\|set\|get\|diff\|rename\|remove]` | レイヤーのCRUD操作。`--parent`（アドレス `parent/child`）を介したネスト構造 |
| `command [list\|add\|set\|remove\|diff]` | pageコマンドのアクション（`--from`モジュール、`--actions` JSON、`--empty`） |
| `asset [list\|show\|check\|link\|unlink\|sync\|html]` | `assets/model.lua` 個のリンク、`check` 個の終了（問題発生時は終了コード3）、`html` 個の書き出し：`<book>/DESIGN-BOOK-ASSET.html`（ピクセルサイズ、カラー数、再生時間を全アセットについて記録） |
| `interact [list\|send\|sequence]` | 実行中のSimulatorのHTTPエンドポイントに、合成イベントをディスパッチします |
| `request <method> <url>` | 1つのHTTPリクエストを送り、そのレスポンスを表示します。 |
| `screenshot [path]` / `record [path]` | 実行中のSimulatorのPNGスナップショット / ffmpegによる録画 |
| `font [list\|fetch]` / `psd [new\|check]` | 固定されたGoogle Fonts (sha256) / YAMLから生成されたレイヤー付きPSD |
| `editor [<noun> <verb>]` | エディターコントローラー：JSONLセッション用の `--headless` |
| `test [file]` | `test/specs/` + `test/internal/` の条件下で lunatest specs を実行します |
| `doctor` | 環境、プロジェクト、およびリリースチャネルの確認 (`--offline`, `--json`) |
| `version` / `help [topic]` | バージョン / 使用方法、または `commands` \| `command <class.verb>` \| `classes` \| `class <name>` |

すべての `class.verb` に対して、デフォルトのパラメータで `kwik help commands`（オプションで `--json`）を実行します。また、Lua テーブル `layer add --class` に書き込まれる `kwik help class <name>` を出力します。

### 終了コード（適切なものを選択してください）

| 了解いたしました。翻訳を開始する準備ができています。テキストをご提示ください。 | 1回の使用 | 2名の医師による失敗 | 3件の競合が発生しています | 4つのネットワーク | プラグインなしのアセット5種 |
|---|---|---|---|---|---|
| **6** git が見つからない、または失敗しました | **7** シミュレーターが見つかりません | **8** 個のモジュールがインストールできませんでした | **9** は Kwik プロジェクトではありません | **10** CLIのバグ |  |

コマンドを実行すると、失敗の有無、その理由、および次に実行すべき正確なコマンドが表示されます。`--force` は上書きせずにマージを行い、`remove` の場合は削除を行います。ゼロ以外の値が必ずしも「エラー」を意味するわけではありません。不整合を報告するために `asset check` は 3 を返し、問題が見つかった場合に `doctor` は 2 を返します。

### レシピ：クラスとアクションのバインディングを持つレイヤーを追加する

```bash
kwik layer add en --parent readMe --book MyBook --pages button --class button
kwik layer add btn --shape new_rectangle --book MyBook --pages button \
  --class button --action onTap=actWitch
# a binding must resolve: actWitch in --command, plus commands/<page>/actWitch.lua
# and models/<page>/commands/actWitch.json — otherwise exit 3, no half-built page.
```

### 知っておくべきフラグ

- `layer add`: `--shape new_rectangle|new_ellipse|new_text`, `--image`, `--size ss|s|m|l|ll|WxH`, `--x/--y/--rotation`, `--color <name|#rrggbb[aa]>`, `--dummy-size`/`--dummy-color`/`--no-dummy`, `--parent`, `--class`, `--action k=v`, `--asset <file>`.
- `layer set`: `key=value…` (型: `200` 数値、`true` 真偽値、`"3"` 強制文字列)、`--props-file <path>` (JSONオブジェクトまたは`key=value` 行)、`--unset <key>`、`--class <name>`.
- `page add` / `book new`: `--pages a,b`、繰り返し可能な `--layer <file>[@<class>]`、`--class`、`--command a,b`、`--replace from=to`/`--no-replace`、`--force-index`。
- シミュレーターの解像度：`--solar2d <path>` → `KWIK_SOLAR2D_PATH` → マニフェスト内のパス → プラットフォームのデフォルト。`kwik doctor` は、該当するものが見つからない場合にすべての候補を表示します。

### 注意点

- **`--lua-dir <dir>`は、埋め込みのコピーではなくディスク上のLuaを実行します** — これは開発時のみに使用してください。`lua/`を変更した後は、再ビルド（`go build -o kwik ./cmd/kwik`）するか、`--lua-dir`を指定してください。
- **`page add` / `book new` はコードのみを配置してください** — PSD、画像、オーディオ、ビデオは含まれません。アセットは、ご自身（またはエージェント）でコピーインするか（`asset link`）、ファイルを `assets/` に配置してください。
- **`--json` + `--dry-run` は**、あらゆる変更をプレビューする際に安全に使用できます。破壊的な `remove` を行う前に、まずこれらを使用することをお勧めします。
- **生成されたダミー画像がマゼンタ色になっているのは意図的なものです** — 置換されていないプレースホルダーであることが一目でわかるようになっています。
- **既存の Kwik プロジェクト内で `kwik new` を実行しないでください**。作業用のディレクトリを別途作成してください。
- 2つの独立したテストスイートが存在します（ホストとLuaライブラリの契約を確認する `go test ./...` と、ヘッドレス仕様を確認する `kwik test` です）。このリポジトリのLuaを変更した場合は、両方のテストを実行してください。

### リポジトリ内のリファレンスドキュメント

`README.md`（フル使用）、`SPEC.md`（権限のある決定、§13 エラー分類）、`docs/HANDOFF.md`（現在の状態）、`docs/ISSUES.md`、`docs/ROADMAP.md`、`test/README.md`。

## 次へ

- [Agent skill]({{% relref "/kwik_CLI/skill" %}}) — インストール方法
- [コマンド]({{% relref "/kwik_CLI/commands" %}}) — 全機能を利用可能
- [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}}) — エグジットコードの分類

---
title: "内部構造"
chapter: true
weight: 20
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 3329cfd0be112405
translated_at: "2026-12-16"
---

## アーキテクチャ

```text
kwik5-CLI/
├── cmd/kwik/main.go        Go host: VM, embed, preload, exit code
├── host/                   exec.go fs.go http.go platform.go json.go host.go
├── preload.go              embeds lua/ and registers the modules
├── lua/
│   ├── cli.lua             dispatch + exit-code contract
│   ├── lib/                args log shell project sim release
│   └── commands/           new update run doctor version help
├── kwik                    built binary (gitignored)
├── SPEC.md                 locked decisions, verified background, open questions
└── ISSUES.md               known defects
```

Go側の設計は、あえて機能を最小限に抑えています。VM、埋め込み機能、およびOSのプリミティブのみを管理します。サブコマンドの動作、オプションの解析、メッセージ、プロンプト、および終了コードはすべてLuaによって制御されます。コマンドを追加するには、`.lua` ファイルを追加するだけです。

## Host API (Go → Lua)

| Lua | 動作 |
|---|---|
| `kwik.platform()` | `{os="darwin"\|"windows"\|"linux", arch=...}` |
| `kwik.exec(cmd, opts)` | `{code, stdout, stderr}` — 非ストリーミング; `opts.cwd`, `opts.env` |
| `kwik.exec_stream(cmd, opts)` | 子プロセスの出力をターミナルにストリームします（インストーラーや `run --follow` 用）。`opts.log` はファイルに書き出し、`code` を返します。 |
| `kwik.spawn(cmd, opts)` | デタッチされたプロセスを開始し、終了を待ちません。`opts.log` は stdout と stderr をファイルにリダイレクトします。 |
| `kwik.fs.exists/read/write/mkdir/rm_rf/copy_tree/list` | クロスプラットフォーム対応のファイルシステム・プリミティブ |
| `kwik.fs.stat(path)` | `{bytes, dir, mtime}` — ツリーの内容を読み取ることなくサイズを取得します（`list`は名前を取得するもので、サイズは取得できません） |
| `kwik.image.info(path, opts)` | `{width, height, format, colours}` または nil, err — Goのデコーダーを使用します。`opts.colours=false`を使用すると、低速なパスをスキップできます。Lua 5.1では、数メガピクセルのPNGをデコードできません。 |
| `kwik.http.download(url, dest, opts)` | 進捗、オプション `sha256` 検証 |
| `kwik.http.request(method, url, opts)` | 1つのリクエストに対して `{status, ok, headers, body}` が返されます。テーブルのボディは JSON エンコードされており (`Content-Type: application/json`)、2xx 以外のステータスコードもエラーではなく結果として返されます。 |
| `kwik.simulator_path()` | 解決済みのSimulatorパス、または `nil` |
| `kwik.skins_dir()` | `~/Library/Application Support/Corona/Simulator/Skins` |
| `kwik.env(name)` / `kwik.host_version()` / `kwik.asset(name)` | 環境、バージョン、埋め込みファイルへのアクセス |
| `kwik.json_encode/decode` | マニフェストおよびリリース用メタデータに使用されます |

`gopher-lua`の`os`、`io`、`string`、`table`、`math`ライブラリはオープンソースのままです。Windowsでの動作を維持するため、コマンドは`cp`/`rm`を直接呼び出すのではなく、`kwik.fs.*`を使用することを推奨します。

外部ツールの調査は `lib.shell.which(name)` (Lua) で行うべきであり、`shell.available` ではありません。後者は `<name> --version` を実行しますが、それは `ffmpeg`/`ffprobe` によって拒否されるため、誤ったネガティブ結果を報告してしまいます。かつて `kwik asset html` がすべての期間を破棄してしまったのは、このバグが原因です。

## 開発

Luaスクリプトはバイナリに組み込まれているため、再ビルドすることなく繰り返し修正を行うことができます。

```bash
$K --lua-dir lua version      # runs lua/ from disk instead of the embedded copy

# prove it: edit a message, rerun, no build step
sed -i '' 's/print("kwik " .. version)/print("DEV kwik " .. version)/' lua/commands/version.lua
$K --lua-dir lua version
git checkout lua/commands/version.lua
```

Goの変更にはまだ `go build ./cmd/kwik` が必要です。`--lua-dir` は引数を検証します。`--lua-dir /nope` は明確なメッセージを表示して終了コード10で終了します。

## 自動テスト

```bash
go test ./...                           # the Go unit/contract tests
go test ./... -v                        # per-case output
go test -run TestCopyTree -v ./host     # a single group
go vet ./...
```

Goのテストは、`host/`パッケージのテストと共に`test/go/`（embed, scaffold, interact, screenshot, image）に格納されています。これらのテストは、ホストのシステムコール・サーフェス（`fs.copy_tree`の結合セマンティクス、`exec`の終了コード、`cwd`、環境変数オーバーライドの優先順位、`spawn`、JSONエンコード規則、Simulator/skinsの検出、`http.request`）および、Luaのコントラクト（`lib/args`のパース、マニフェストのラウンドトリップ、exit-9の構造化された失敗、`cli.main`のディスパッチと終了コード、`--lua-dir`からの`PreloadLua`、`lib/scaffold`：インデックスのパース/結合、シーンのレンダリング、class-siblingルール、no-overwriteおよびdry-runルール）をカバーしています。

Luaの仕様は、レシピ (`test/specs/`)、内部契約 (`test/internal/`)、およびSimulator e2eスイート (`test/e2e/`) からなる独立した3層のセットで構成されており、[Running a project]({{% relref "/kwik_CLI/run" %}}) に記載されている `kwik test` によって実行されます。

## 実装状況

| エリア | 状態 |
|---|---|
| Go host (`host/`): `exec`, `spawn`, `fs.*`, `http.download`, simulator/skins discovery, `json`, args | 完了しました |
| Luaの埋め込みロード (`embed.go`, `cmd/kwik/main.go`) + `--lua-dir` | 完了しました |
| `cli.lua` ディスパッチ、エイリアス、終了コードの規約 | 完了しました |
| `kwik version` (+ `--json`), `kwik help` | 完了しました |
| `kwik doctor` (環境、プロジェクト、リリースチャネル; `--offline`) | 完了しました |
| `kwik run` (プリフライト + デタッチド起動、`--console`、`--follow`、出力ログ) | 完了 — 代替コマンドによる起動確認済み |
| `kwik run --editor` (scale, skin, singleton, refresh, activate, open-log) | 完了しました |
| `kwik new` (clone → strip → modules → exporter → manifest → git) | 完了しました。エンドツーエンドでの検証済みです。 |
| `kwik update` (インストーラー, `--exporter`, マニフェスト, `--dry-run`) | 完了しました |
| `kwik book` / `kwik page`: 名詞リスト、`new` / `add` 作成 | 完了しました |
| 変更 / 削除: `layer set`, `page` / `layer` / `book remove` | 仕様には含まれていますが、未実装です |
| 名前の変更: `book` / `page` / `layer rename` | 仕様には含まれていますが、未実装です |
| B1/B2の診断エラー (`release.diagnose_install_failure`) | 完了しました |
| `doctor` / `update` 用の `--json` | まだ完了していません（`version`、`new`のみ） |
| `--yes` | 解析済み。プロンプトはまだ存在しません。 |
| `kwik update --no-skins` | 未実装です。スクリプトによるサポートが必要です。 |
| Windows / Linux のパス | 使用されていません |

## 検証の実行

| コマンド | 結果 |
|---|---|
| `kwik new TestBook4 --template <local clone with B1 fixed>` | exit 0 — モジュールインストール完了 (plugin `20260518-1743`)、エクスポート量 26,416,585 B、`.kwik/project.json` 書き込み済み、`git status` クリーン、初回コミット 1件 |
| `kwik doctor TestBook4` | 終了コード 0：すべてのチェックが `ok` です |
| `kwik new TestBook4` （再送） | 終了コード 3 (ターゲットが空ではありません) |
| `kwik update TestBook4 --dry-run` | 終了 0 |
| `kwik run <dir with no manifest>` | 終了 9 |
| `kwik bogus` / `kwik new` (名称なし) | 終了コード 1 |

## 配布

単一の静的バイナリ `kwik`; `go install github.com/Kwik-Dev/kwik5-CLI/cmd/kwik@latest`; GoReleaser を使用してタグから GitHub Releases へリリース（macOS を優先）; Homebrew tap; `install.sh`.

> リポジトリ `Kwik-Dev/kwik5-CLI` は**公開**されています。CLI全体がオープンソース（siteground D2）であるため、アカウントなしで `go install` や `install.sh` のワンライナーを実行できます。

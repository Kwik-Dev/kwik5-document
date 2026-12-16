---
title: "すべてローカル環境で実行する"
weight: 15
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 018e2d7da2dd4d65
translated_at: "2026-12-16"
---

Kwik 5は、kwiksher.comのアカウントやKwik Cloudがなくても動作します。Cloudflare上のWorker、`kwik cloud render`の背後にあるRunpod GPU、クレジット台帳、そしてPolarによるライセンスチェックといったホスト側の機能は、**これらのリポジトリのいずれにも含まれておらず**、含まれることもありません。それらは有料製品だからです。これらのリポジトリに含まれているのは、ブックに必要なすべての機能であり、そのすべてがlocalhost上で動作します。

ルールは1つだけです。ベンダーに到達可能なものはすべてデフォルトでループバックを使用し、それが不可能な場合は、フラグまたは環境変数を使用して別の場所を指定します。

## 実際にマシンから外部へ出力されるもの

| 何でしょうか？ | 保存先 | 別の場所を指定する方法 |
|---|---|---|
| `install.sh` — `kwik` バイナリ | GitHub Releases, `Kwik-Dev/kwik5-CLI` | `KWIK_REPO=owner/repo`, `KWIK_VERSION`, `KWIK_INSTALL_DIR` |
| `kwik new` — プロジェクトのスケルトン | `git clone https://github.com/Kwik-Dev/kwik5-project-template.git` @ `develop` | `--template <path-or-url>`, `--branch <ref>` |
| `kwik install` / `kwik update` — モジュールとパネル | GitHub Releases: `kwik5-plugin.tgz`、そして`.ccx` | `--plugin <file.tgz>`, `--tag <tag>`, `--frozen` |
| `kwik cloud …`、TUIのクラウドペイン | Worker, `https://kwik5-cloud-api.kwiksher.workers.dev` | `KWIK_CLOUD_URL`, `kwik cloud login --endpoint <url>` |
| `kwik script run render_*`, `upscale_plates` | Guaardvark, `http://localhost:5055` | `GUAARDVARK_URL`, `GUAARDVARK_SERVER`, `GUAARDVARK_CLI`, `GUAARDVARK_VIDEO_DIR` |
| パネル、Simulator、実行中のブック | 何もありません — kwik-CLI が `.kwik/exporter/` 内のファイルを通じてパネルを制御します | — |
| このマニュアル、およびサイト | `hugo` | `--baseURL`; `hugo.toml` はデフォルトで `http://localhost:1313/` に設定されています |

マニュアルのリリースビルドは、`kwiksher.com` が表示される予定の唯一の場所です：`hugo --baseURL https://kwiksher.com/cloud-sandbox/reference/`。フォーク版には、独自のものが含まれます。

## アカウント不要の完全なローカルビルド

3つのリポジトリは兄弟リポジトリとしてクローンされます。これは、packerの `lua/plugin` がシンボリックリンク（`ln -s ../../kwik5-plugin ./plugin`）であり、exporterのコピー用スクリプトがその場所にあるテンプレートを探すためです。

```bash
git clone https://github.com/Kwik-Dev/kwik5-CLI
git clone https://github.com/Kwik-Dev/kwik5-plugin
git clone https://github.com/Kwik-Dev/kwik5-plugin_build
git clone https://github.com/Kwik-Dev/kwik5-project-template

# 1. the CLI, from source
cd kwik5-CLI && make check && go build -o kwik ./cmd/kwik

# 2. the plugin tarball, locally — no upload, no PAT
cd ../kwik5-plugin_build && ./build.sh --no-upload     # → kwik5-plugin.tgz

# 3. a project from your own checkout of the skeleton
cd .. && kwik5-CLI/kwik new mybook --template ./kwik5-project-template --no-exporter

# 4. the plugin you just built, into that project
cd mybook && ../kwik5-CLI/kwik install --plugin ../kwik5-plugin_build/kwik5-plugin.tgz

kwik5-CLI/kwik run .          # Solar2D Simulator
```

そのシーケンスに関する4つのポイント：

- **`--plugin` はプラグインツリーのみをインストールします。** ローカルの tarball にはリリース情報が含まれていないため、サードパーティの `lua_modules` と Simulator スキンはどちらもスキップされます（`lib/install.lua` がそのパスの `modules, skins = false, false` を設定します）。ブックにモジュールが必要な場合は、手動で `Solar2D/lua_modules/` にコピーしてください。エディタにスキンが必要な場合は、`kwik` が `share/scripts/` 内に全8種類（各 `_mac` および `_win` バリアント）を格納しており、`kwik install` がこれら4つを Simulator の `Skins/` ディレクトリに書き込みます。

| ソース (`share/scripts/`) | 出力先 (`Skins/`) |
|---|---|
| `kwikEditorLandscape_mac.lua` | `kwikEditorLandscape.lua` |
| `kwikEditorLandscape2x_mac.lua` | `kwikEditorLandscape2x.lua` |
| `kwikEditorPortrait_mac.lua` | `kwikEditorPortrait.lua` |
| `kwikEditorPortrait2x_mac.lua` | `kwikEditorPortrait2x.lua` |

- **`--template` はパスを受け取ります。`git clone` は URL と同様にローカルディレクトリも受け入れ、`--branch` はクローンしたリファレンスを固定します。**
- このパネルはオフラインでも使用可能です。`--no-exporter`を使用すると、約25 MBの`.ccx`のダウンロードをスキップできます。`./copy_photoshop.sh && ./copy_solar2d.sh && bun run prod`を使用して自身でビルドし、その後UXP Developer Toolで`dist/`をロードするか、そこでパッケージ化してください。`kwik update --exporter`はあくまで利便性を重視した方法です。
- **ライセンスキーの入力は一切不要です。** `kwik cloud` は唯一キーを要求するコマンドですが、そのシーケンスには含まれていません。

## Kwik Cloud エンドポイント

`kwik cloud login`は、`0600`モードの`cloud.json`にキーとエンドポイントを保存します。

```text
$KWIK_HOME/cloud.json                       # when KWIK_HOME is set
~/Library/Application Support/kwik/cloud.json   # macOS
$XDG_CONFIG_HOME/kwik/cloud.json            # elsewhere (default ~/.config/kwik/cloud.json)
```

エンドポイントは、まず `KWIK_CLOUD_URL`、次に保存された `endpoint`、最後に `lua/lib/cloud.lua` にハードコードされた Worker のホスト名という順序で解決されます。そのため、マシンをローカルサーバーに向けるには、一つの環境変数を使用します：

```bash
export KWIK_CLOUD_URL=http://127.0.0.1:8080
kwik cloud login --endpoint http://127.0.0.1:8080     # also persists it
kwik cloud status                                     # endpoint, key fingerprint, balance
```

契約を満たしているサーバーがあれば十分です。kwik-CLIは `authorization: Bearer <key>` を送信し、JSONを読み取ります。

| リクエスト | 回答 |
|---|---|
| `GET /v1/credits` | `{ credits_available, credit_usd, top_up_url, tools[] }` |
| `POST /v1/jobs` | `202 { job_id, state, credits_estimated, credits_available }` または `402 { error="insufficient_credits", estimated_cost, top_up_url }` |
| `GET /v1/jobs/<id>` | `{ job_id, state, credits_charged, output_url }` |

`top_up_url`はCLIからではなくサーバーから取得されるため、ローカル環境がユーザーの遷移先を決定します。`kwiksher.com/credits`がハードコードされているわけではありません。ステータスコードのマッピング（ok / unauthorized / refused / offline / failed、および終了コード0–8）は、`lua/lib/cloud.lua`と`lua/commands/cloud.lua`に定義されています。

ローカルサーバーでは代替できないもの、それは**GPUです。** `kwik cloud render` キューはプロダクション環境のWorkerで処理され、Runpodのクレジットを消費します。セルフホストによる同等の環境については、次のセクションで説明します。

## Guaardvarkをローカルで使用する

[Guaardvark](https://github.com/Kwik-Dev/guaardvark) は、ComfyUI、LLM、オーディオ、そして `biscuit-comes-home` の背後にあるアートパイプラインを担うローカル生成エンジンです。これは独自のインストール環境を持つ独立したプロジェクトであり、レンダリングを指示した際に CLI のスクリプトセットが通信を行う対象となります。詳細については、フォークやブランチ、ドキュメントが公開されている [Guaardvark]({{% relref "/oss/guaardvark" %}}) の専用ページをご覧ください。

```bash
# in a guaardvark checkout
./start.sh          # first run installs; UI → http://localhost:5173
```

| 何でしょうか？ | どこで |
|---|---|
| API | `http://localhost:5000`、および **macOS 上での `5055`**（`start.sh` が `FLASK_PORT=5055` を書き込みます） |
| ヘルス | `/api/health` |
| Web UI | `http://localhost:5173` |
| MCP (エージェント) | `python -m backend.mcp http` から `127.0.0.1:8788/mcp` へ。デフォルトではループバック設定になっています。 |
| 認証 | `X-API-Key` ヘッダー; `GUAARDVARK_API_KEY` クライアント内 |

専用のクライアントが、`GUAARDVARK_SERVER` / `LLX_SERVER`、次に `start.sh` が作成した `~/.guaardvark/runtime.json`、続いて `.env` リポジトリ内の `FLASK_PORT`、そして `~/.guaardvark/cli.json` の順でサーバーを解決します。コンソールスクリプトの名前は `guaardvark` です。

CLIに組み込まれたスクリプトは、単一の変数名を共有して**いない**点に注意してください。これがよくある落とし穴です。

| スクリプト | 変数 | デフォルト |
|---|---|---|
| `share/scripts/render_pages.py` | `GUAARDVARK_SERVER` | `http://127.0.0.1:5055` |
| `share/scripts/render_local.py` | `GUAARDVARK_URL` | `http://localhost:5055` |
| `share/scripts/upscale_plates.py` | `GUAARDVARK_CLI` | `PATH`上の`guaardvark`バイナリ |
| `share/scripts/render_local.py` | `GUAARDVARK_VIDEO_DIR` | 開発者のためのパス — **こちらを設定** |

5055ポートでGuaardvarkが動作しているMac以外の環境では、セット全体を明示的に設定してください。

```bash
export GUAARDVARK_SERVER=http://127.0.0.1:5000      # render_pages.py
export GUAARDVARK_URL=http://127.0.0.1:5000         # render_local.py
export GUAARDVARK_CLI=/path/to/venv/bin/guaardvark  # upscale_plates.py
export GUAARDVARK_VIDEO_DIR=$HOME/guaardvark/data/uploads/Videos
export GUAARDVARK_API_KEY=…                         # if the server requires one

kwik script run render_pages p1 --dry-run          # positional pages; also --all, --force
kwik script run render_local --page p1 --list      # what is pending
```

`render_pages.py`と`render_local.py`は`--server <url>`も受け付けることができ、これを使用するとその実行時における環境変数の設定よりも優先されます。

`GUAARDVARK_VIDEO_DIR`には適切なデフォルト値がありません。これはサーバーが書き出した動画が保存されるディレクトリを指しており、CLIは動画をダウンロードするのではなく、ファイルシステムから直接読み取ります。この設定を未設定のままにしておくと、`render_local`は開発者のローカル環境にある、あなたの環境には存在しないパスを探しに行ってしまいます。

生成プロセスを必要としないブック — `kwik new`、`kwik run`、エディタ、ページ、レイヤー、コマンド、アセット、`psd`、`icon`、`ogv`、`record`のすべてにおいて、Guaardvarkを一切呼び出すことはありません。

## フォークの場合：ハードコードされた座標

いくつかの文字列は、それぞれが唯一無二の存在であるため、設計上設定を変更できないようになっています。以下は、フォークで編集が必要な項目の全リストです。

| ファイル | 何でしょうか？ |
|---|---|
| `kwik5-CLI/lua/lib/release.lua` | `M.OWNER = "Kwik-Dev"` — すべてのリリースの配信チャネルが属するアカウントです。`M.API` は GitHub 自体をミラーリングしている場合に使用します。 |
| `kwik5-CLI/lua/lib/cloud.lua` | `M.DEFAULT_ENDPOINT` — クラウドホストを動かす、たった一行のコード |
| `kwik5-document/hugo.toml` | `baseURL` (localhostですでに起動中) と、`Kwik-Dev/kwik5-document`の「このページを編集」へリンクしている`params.editURL` |
| `kwik5-guides/guides/` | deploy laneによってコマンドライン経由で渡される独自の`baseURL` |

`KWIK_TEST_RELEASE_API` はリリース情報の検索において `api.github.com` の代わりとしても機能しますが、これは**テスト用のシーム（test seam）**です。デフォルトでは設定されておらず、ヘルプや README にも記載されていません。フォークを作成する場合は、これに依存するのではなく `M.API` を変更するようにしてください。

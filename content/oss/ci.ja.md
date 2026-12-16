---
title: "CIワークフロー"
weight: 20
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 29d78abe3b16530e
translated_at: "2026-12-16"
---


5つのリポジトリに9つのワークフローファイルが含まれています。その多くは単一のジョブですが、Kwik Pluginと`plugin_movie`のものはそれらがマトリックス状になっています。すべてのワークフローは2つのルールに基づいています。まず、リポジトリは、そのランナー上で実行可能であることを証明できるビルドを実行します。そして、ワークフローは自身のリポジトリでビルドされたもののみを公開します。

この章で、フォークされたリポジトリだけは表にまとめられていません。`guaardvark`はアップストリームのワークフローに加え、独自のワークフロー（`ci.yml`、`cla.yml`、`codeql.yml`、`inbound-guard.yml`、`release.yml`）を実行していますが、そのどれも`kwik install`が解決するものを公開することはありません。つまり、それらに依存するダウンストリームの要素は存在せず、またそれらのドキュメントはここではなく、プロジェクトのドキュメント管理場所に保管されています。

| ワークフロー | リポジトリ | トリガー | ランナー | 結果 |
|---|---|---|---|---|
| `ci.yml` | `kwik5-CLI` | すべてのプッシュ、すべてのPR | `macos-latest` | ビルド + vet + 両方のスイート |
| `release.yml` | `kwik5-CLI` | `v*` タグ、dispatch | `macos-latest` | GoReleaserによるアーカイブ |
| `versions.yml` | `kwik5-CLI` | `repository_dispatch`, 毎日 04:17, 送信 | `ubuntu-latest` | アップデートフィード、コミット済み |
| `release.yaml` | `kwik5-plugin` | `[0-9]*` タグ、dispatch | **`windows-latest`** | `kwik5-plugin.tgz` |
| `kwik-base-proj.yaml` | `kwik5-plugin` | push to `main`、dispatch | `ubuntu-latest` | テンプレートへのコミット |
| `kwik-exporter.yaml` | `kwik5-exporter` | `v[0-9]*` タグ、dispatch | `ubuntu-latest` | `.ccx` + `version.txt` |
| `release.yaml` | `kwik5-project-template` | push to `main`、dispatch | `ubuntu-latest` | タグ + `version.txt` |
| `docs.yml` | `kwik5-document` | すべてのPR、`main`へのプッシュ、およびdispatch | `ubuntu-latest` | 成果物としてのビルド済みマニュアル |
| `build.yml` | `plugin_movie` | `main`、`v*`タグへのプッシュ、PR、dispatch | macOS ×2, Ubuntu, Windows | 1つのZIPファイルで4つのプラットフォームに対応 |

`kwik5-guides`、`kwik5-sample-books`、`kwikTheCat`、`biscuit-comes-home`、`Solar2D-Graphics-Extensions`、および`kwik5-plugin_build`には、独自のワークフローは存在しません。サイトはデプロイレーンによって構築され、ブックはCIで検証可能なものを何も構築せず、拡張機能は現在XcodeとRustによる開発途上の状態にあります。また、パッカーは`kwik5-plugin`のリリースジョブ内の特定のコミット内で使用されます。リリースセットの中で唯一の例外は`plugin_movie`です。4つのプラットフォームに対応したネイティブビルドは、まさにCIが得意とする分野です。

```mermaid
flowchart LR
  plugin[kwik5-plugin<br>release.yaml] --> tgz[kwik5-plugin.tgz]
  exporter[kwik5-exporter<br>kwik-exporter.yaml] --> ccx["*.ccx + version.txt"]
  template[kwik5-project-template<br>release.yaml] --> snack[tag + version.txt]
  cli[kwik5-CLI<br>release.yml] --> bins[kwik_*.tar.gz]

  tgz --> feed["kwik5-CLI/versions.json<br>versions.yml"]
  ccx --> feed
  snack --> feed

  exporter -. reads base-proj .-> template
  pluginbuild[kwik5-plugin_build<br>pinned commit] -. packs .-> plugin
  feed -. one GET .-> user[["kwik run / doctor"]]
```

## `kwik5-CLI`

**`ci.yml`** — `push`、`pull_request`、`macos-latest`、および`permissions: contents: read`。以下の6つのステップで行われます：チェックアウト、`setup-go`（`go.mod`からバージョンを読み取り、モジュールキャッシュをオンにする）、`go build -o kwik ./cmd/kwik`、`go vet ./...`、`go test ./...`、`./kwik test`。

ビルドステップは単なる形式的なものではありません。`go build` は `//go:embed all:lua` ツリーもコンパイルするため、Lua ファイルに構文エラーがある場合は、テストが成功したように見える前にその時点でエラーとなります。`./kwik test` は2つ目のスイートです。`test/specs` と `test/internal` にある lunatest の仕様については、ランナー上に `~/GitHub/kwik5-sample-books` が存在しないため、リファレンスによる制限があるケースはスキップされます。

**`release.yml`** — `v*` タグ、またはスナップショット用の `workflow_dispatch` です。GoReleaser が変更履歴を読み取ってチェンジログを作成するため、`fetch-depth: 0` が必要です。まず `go test ./...` を実行し、次に `goreleaser-action@v6` (`~> v2`) を実行します。これは `release --clean` タグ、または `release --snapshot --clean` ディスパッチに対して行われます。`.goreleaser.yaml` は、darwin および linux の amd64 と arm64 用に、1つの静的バイナリ (`CGO_ENABLED=0`) をビルドし、`install.sh` が指定する正確な名前の `kwik_<version>_<os>_<arch>.tar.gz` としてアーカイブします。

**`versions.yml`** — アップデートフィード（`versions.json`）です。これはインストール用のソースではなく、*通知*用のチャネルです。ETagを使用した1回のGETリクエストで済むため、4回のAPIコールを必要とせず、`kwik run`のオフライン動作と高速なレスポンスを実現しています。3つのトリガー、1つのジョブ、そしてキャンセルされない`concurrency: version-feed`：

- `repository_dispatch` (`event_type: release`) は `{channel, tag, protocol?}` を持ち、そのリリースをそのまま適用します。プロダクション環境のリポジトリには、ここに書き込み権限を持つ `VERSIONS_TOKEN` が必要です。
- `schedule`（毎日、`17 4 * * *`）および`workflow_dispatch`は`tools/update_versions.py --query`を実行します。ジョブのトークンが読み取り可能なチャンネルを更新し、それ以外のチャンネルについては、値をnullにすることなくそのまま報告します。
- 変更があった場合にのみ、`versions.json`をコミットします。`git push origin HEAD:$GITHUB_REF_NAME`

## `kwik5-plugin`

**`release.yaml`** — `[0-9]*` タグ、または既存のタグを指定するディスパッチ。Windowsでは、意図的に：

- ツール一式は `kwik5-plugin_build` から**特定のコミット** (`TOOLING_REF: 3dcadd1…`) でチェックアウトされているため、パッカーを変更してもこのリポジトリ内でのコミットとして扱われ、副作用は発生しません。
- ソースは `git archive HEAD | tar -x -C tooling/lua/plugin` でステージされているため、`.git/` や未追跡のスクラッチがアーティファクトに到達することはありません。
- `version.txt` にはタグ（コミットされた値は `0.0.0-dev`）が付与され、もし設定されていない場合は `requires.cli=` のフロアが設定されます。
- コミットされた `luac` が Mach-O x86_64 であるため、`bin/luac.exe` は `bin/luac` の代わりにコピーされます。このファイルは Linux では使用できず、arm64 macOS では Rosetta に依存しますが、同じディレクトリにはすでに PE32 版が含まれているためです。
- `bash build.sh --no-upload` は `kwik5-plugin.tgz` を生成します。`build.sh` の `.zip` 部分には、Windows には存在しない Info-ZIP `zip` が必要です。`build.sh` には `set -e` がないため、tarball は引き続きビルドされます。

リリースが正当なものであることを確認するために、以下の3つの簡便な検証を行います。まず、ファイルが存在すること、次にその中の `version.txt` が公開されているタグと一致すること、そして `kwik.lua` + `metadata.lua` がエントリであることを確認します。タグが存在する場合は `gh release upload --clobber`、そうでない場合は `gh release create` となります。アセットが失われたタグは、再タグ付けではなく、ディスパッチによって修復されます。最後のステップではバージョンフィードへディスパッチを行いますが、これは `continue-on-error: true` です。通知の送信に失敗したことが原因で、リリースが失敗することは決してあってはなりません。

**`kwik-base-proj.yaml`** — `main` または dispatch へプッシュします。これは `develop` 上の `kwik5-project-template` をクローンし、`UXP/kwik-exporter/kwik/base-proj/Solar2D/lua_modules/kwiksher/resources/template` に `resources/template` をコピーして、`API_TOKEN_GITHUB` でコミットします。これは**レガシー**なパスです。現在のエクスポート機能は、ビルド時にテンプレートのチェックアウトから `base-proj` 自体を実体化させるため、このワークフローは生成されたディレクトリへのセカンドライターとなります。使用する前に知っておくべき点が2つあります。一つは、他のチェーンが `main` に進む間、これは `branch: develop` を固定すること。もう一つは、クローン操作とプッシュ操作でリポジトリの名称が異なる（`kwiksher` と `Kwik-Dev`）ことです。

## `kwik5-exporter`

**`kwik-exporter.yaml`** — `v[0-9]*`タグ、または`tag`（既存である必要があります）と`template_ref`（デフォルトは`develop`）を指定したディスパッチ。`concurrency: release-exporter-${{ github.ref_name }}`、タイムアウトは30分です。

1. このリポジトリをチェックアウトし、`Kwik-Dev/kwik5-project-template` の `TEMPLATE_REF` を `kwik5-project-template/` へ — **ビルド入力としてのみ** — チェックアウトします。テンプレートは公開されているため、ジョブ自身のトークンで読み取ることが可能です。PATや書き込み権限は必要ありません。
2. Node `20.x` と bun `1.2.x`、次に `bun install --frozen-lockfile`、そして `bunx patch-package`。
3. `KWIK5_TEMPLATE_DIR`、`KWIK5_TEMPLATE_SOLAR2D`、`KWIK5_TEMPLATE_RESOURCE_DIR`を使用して、そのチェックアウトに対して`copy_photoshop.sh` + `copy_solar2d.sh`を実行します。`prod`を直接実行すると、プリビルドのガードがスキップされてしまうため、このステップによって`base-proj`が生成されます。
4. `bun run test:exporter`、次に`bun run prod`。
5. `dist/`と`plugin/`から新しい`stage/com.kwiksher.kwik5`を組み立て、次に**ペイロードを検証します**。`main.js`、`manifest.json`、`icons`、`kwik/base-proj/Solar2D/main.lua`、リソーステンプレート、および`kwik/base-proj/Photoshop/book`がすべて存在している必要があります。インストール後に最初の`kwik new`で失敗してしまうパネルが、このツールによって防止される失敗の例です。
6. `plugin/manifest.json`からバージョンを、`PROTOCOL.md`の最初の見出し（`# Kwik Exporter protocol — vN`）からプロトコルを読み取ります。どちらかが欠けている場合は、実行に失敗します。
7. `zip -r -X` を `com.kwiksher.kwik5.exporter_PS.ccx` へステージングします。これは、Photoshopがインストールする形式であり、`<repo>/releases/latest/download/…` が提供するプラグインフォルダをルートとするzipファイルです。
8. `version.txt` (`version=`, `protocol=`, `requires.cli=>=0.1.0`) を作成し、両方の資産を公開またはアップロードしてください。

`kwik update`が名前で取得するため、`.ccx`の名前とレイアウトは維持されます。もう他のリポジトリにプッシュされることはありません。そのプッシュは、リリースされた`.ccx`が、その構築元であるパネルに対して遅延を引き起こす原因となった`develop`対`main`のレースコンディションでした。

## `kwik5-project-template`

**`release.yaml`** — `main` または dispatch へプッシュします。`contents: write` かかる作業時間は10分程度です。`CURRENT_DATETIME=YYYYMMDD-HHMM` を `Asia/Tokyo` で計算し、`version.txt`（そのスナップショットである `version=`、`requires.cli=>=0.1.0`）を書き込み、注釈付きのタグを作成してプッシュします。その後、`softprops/action-gh-release` が `version.txt` と、ソースアーカイブがアーティファクトであることを示す本文を添付します。自身でビルドしたものではないものは一切パッケージ化しません。`.ccx` と tarball は、それらをビルドしたリポジトリに属するものです。

`requires.plugin` はあえて除外しています。プラグインのリリースは、本日は特定の日付のスナップショットであるため、2つのリリース間で `>=` を行っても、文字列の比較が行われるだけで意味をなさないためです。

## `kwik5-document`

**`docs.yml`** — すべてのプルリクエスト、`main`へのすべてのプッシュ、そしてディスパッチ。マニュアルは**ここからデプロイされるわけではありません**。そのコンシューマーは `Kwik-Dev/kwik5-siteground` であり、その `deploy/site.sh` がコミット `deploy/reference.lock` をピン留めしてこのツリーをビルドし、`/cloud-sandbox/reference/` で配信します。ここでのミスは、誰かが公開するまで表面化しません。それこそが、ビルドジョブが存在する理由です。

`fetch-depth: 1`（時間を要するのは履歴ではなく、テーマモジュールのキャッシュです）、`peaceiris/actions-hugo`を介して`0.166.0` **extended**を使用し、その後に4つのゲートが続きます：

1. `hugo --minify --baseURL https://kwiksher.com/cloud-sandbox/reference/ --destination "$RUNNER_TEMP/site"` — *公開済み*のbaseURLです。パスのバグが発生した場合、サイト上ではなくここで確認できます。
2. `python3 scripts/check-docs.py` — パイプ記号としてレンダリングされるテーブル、およびリンク先が存在しない内部リンク。
3. the build is not empty: more than 50 pages, an `index.html`, and a `searchindex*.js` (without it, search is dead on arrival).
4. レンダリングされたページをレビュアーが確認できるよう、ビルドされたサイトの`actions/upload-artifact`を7日間保持します。

## `plugin_movie`

**`build.yml`** — `main`へのプッシュ、あらゆる`v*`タグ、すべてのプルリクエスト、およびディスパッチが対象です。ネイティブビルドにはコストがかかり、古いビルドは価値がなくなるため、`cancel-in-progress: true`を使用して`concurrency: ${{ github.workflow }}-${{ github.ref }}`を行います。

| 仕事 | ランナー | 証明します |
|---|---|---|
| `macos` | `macos-latest` | `plugin_movie.dylib`はユニバーサルです。`lipo -archs`には`arm64`と`x86_64`の両方をリストする必要があり、`luaopen_plugin_movie`をエクスポートします。 |
| `ios` | `macos-latest` | `BuiltPlugin/iphone/libplugin_movie.a` (device) と `iphone-sim` が両方存在しています |
| `android` | `ubuntu-latest` | 4つのABIに対応した`libplugin.movie.so`、さらに`android.tgz` |
| `windows` | `windows-latest` | Coronaのインポートライブラリが存在しない場合の、MSVCコンパイルチェック、または`plugin_movie.dll` |
| `package` | `ubuntu-latest` | one `plugin.movie-<version>.zip`; `v*`タグまたはディスパッチでのみ公開されます |

3つの詳細こそが、その核心です。

- Corona SDKは、あらかじめ用意されたものを利用するのではなく、プロビジョニングされます。`ci/corona-native.sh`は、固定されたSolar2Dのコミットから、ヘッダー、Lua 5.1、およびコミットされた`shared/generated/plugin_movie.c`をコピーする`lua2c`スタブを含む、`CORONA_ROOT`の形状をしたツリーを構築します。再配布可能なものは一切不要で、グローバルにインストールされることもありません。
- **Android NDKが見つかり、固定されました。** ランナーにNDKがプリインストールされている場合はそれを使用し、そうでない場合は `dl.google.com` から r27c をダウンロードします。依存関係のチェーンにサードパーティのアクションは含まれていません。
- シンボルチェックの有無が、macOSでのジョブを実行する価値を決める理由です。`grep`が早期に終了すると、`set -o pipefail`における`nm | grep -q`がSIGPIPEで失敗するため、`grep`の前に`nm -g`を変数に格納しておく必要があります。

Windowsのジョブはコンパイルチェックを行いますが、もし秘密の `CORONA_WIN_SDK_URL` がCorona Windowsのインポートライブラリのzipファイルを指している場合は、パッケージ化されたアーティファクトにそれが何であるかを示す `win32/BUILD-MODE.txt` が付与されます。これにより、パッケージジョブはDLLが存在しない状態で出荷してしまう代わりに、警告を表示するようになります。

## `kwik5-guides`とサイトのデプロイ

このサイトのリポジトリ自体にはワークフローは含まれていません。`kwik5-siteground`の`site.yml`が、`deploy/guides.lock`で指定されたコミットをチェックアウトし、プッシュやPRのたびに認証なしで`deploy/site.sh cloud --build-only`と`deploy/site.sh cloud-sandbox --build-only --no-reference`を実行します。公開は`workflow_dispatch`のみで行われます。この「ピン留め」が重要なポイントです。もしピン留めされていなければ、`kwik5-guides`が更新されるたびにサイトが再公開されてしまいます。

## チェーンがまだ途切れる箇所

上記のワークフローには2つの残存事項が見受けられます。実行結果が正常（グリーン）であっても、信頼する前に両方を確認しておくことを推奨します。

- 生成されたディレクトリには2つの書き込みプロセスが存在しています。`kwik5-plugin`の`kwik-base-proj.yaml`は依然としてテンプレートの`develop`に`resources/template`をコミットしますが、エクスポート時はエクスポート独自のチェックアウトから`base-proj`をビルドします。このうち一方は冗長であり、リリースで使用されるのはエクスポートによるものです。
- **`copy_solar2d.sh` が、存在しないファイルを依然としてコピーしています。** テンプレートから `update_kwik.sh`、`update_kwik.bat`、`Scripts/*.reg` をコピーしようとしますが、すべての実行ファイルが CLI に移行されて以降、これらは同梱されていません。`set -e` がある場合、これらを含めずにテンプレートをチェックアウトすると、スクリプトが中断され、リソーステンプレートを含むそれ以降のすべての処理が停止してしまいます。もしエクスポートのリリースジョブが “Materialise plugin/kwik/base-proj” で停止している場合は、この行を確認してください。

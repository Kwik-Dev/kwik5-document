---
title: "リポジトリを手動で構築する"
weight: 10
translation: machine
translated_model: gemma4:26b-mlx
source_hash: d1827ca1236e64fa
translated_at: "2026-12-16"
---


Kwikが作成した12のレポジトリのうち、公開する価値のあるアーティファクトを生成するのは5つだけです。残りのレポジトリは、実行、チェック、または閲覧することのみを目的として構築されています。例えば、あるブックはSimulatorで開かれ、あるサイトは`hugo`の呼び出しによって動作し、3つのレポジトリにはコンパイル対象となるものが一切含まれていません。以下の順序は依存関係の順序を示しています。エクスポートには`kwik5-project-template`のチェックアウトが必要であり、プラグインのtarballは`kwik5-plugin_build`によってパッケージ化されます。

`guaardvark`（この章のフォーク）はテーブルには含まれていません。ここからビルドされることも、何かを公開することもありません。独自のインストーラー（`./start.sh`、またはGPU composeファイル）が、[`Running it all locally`]({{% relref "/oss/local" %}})によって制御されます。

## 各ツリーの要件

| リポジトリ | ツールチェーン | それを証明するコマンド |
|---|---|---|
| `kwik5-CLI` | Go 1.26以降、`git`、`curl` | `make check` |
| `kwik5-plugin` | なし — Lua ソース | `kwik5-plugin_build`内の`./build.sh --no-upload` |
| `kwik5-exporter` | bun、Node 20 (webpack用) | `bun run build && bun run test:exporter` |
| `kwik5-project-template` | なし | `git clone` を開いて、ツリーを確認してください |
| `kwik5-document` | Hugo 0.166 **拡張版** | `hugo` + `python3 scripts/check-docs.py` |
| `kwik5-guides` | Hugo 0.166 **拡張版** | `cd guides && hugo` |
| `kwik5-sample-books` | なし (`.psd` + 生成された Lua) | Simulatorでブックを開く |
| `kwikTheCat` | なし (`.psd` + コミット済み Lua) | Simulatorでブックを開くか、アプリとしてビルドしてください |
| `biscuit-comes-home` | python3 + `uv`, `pyyaml` `pillow` `psd-tools` | `Scripts/build_book.sh --check` |
| `Solar2D-Graphics-Extensions` | Xcode、Rust (`resvg`)、および Solar2D ネイティブビルド | `mac/build.sh` |
| `plugin_movie` | Xcode、MSVC、Android NDK、および Corona プラグインのヘッダーファイル | `ci/corona-native.sh` + `mac/build.sh` |
| `kwik5-plugin_build` | bash, コミットされた `bin/luac` | `./build.sh --no-upload` |

それらを並べて複製してください。エクスポート用の2つのコピー用スクリプトはデフォルトで `~/GitHub/kwik5-project-template` に設定されており、パッカーは独自のチェックアウトの横でデフォルトとして `lua/plugin` に設定されています。すべてのパスには、これを上書きするための環境変数または引数が用意されています。

## `kwik5-CLI`

```bash
cd kwik5-CLI
go build -o kwik ./cmd/kwik     # also compiles the //go:embed all:lua tree

make check                      # the bar: build, gofmt, go test, then every spec
./kwik test                     # the same specs, with the reference-gated ones skipped
```

`make check`には、`build`、`fmt-check`（`gofmt -l`のような不完全なリストはNGです）、`go-test`、`specs`の4つのターゲットがあります。`specs`は`./kwik test test/internal/`を実行します。一部の仕様では兄弟となる`~/GitHub/kwik5-sample-books`のチェックアウトが必要ですが、それがない場合はスキップされます。CI環境ではこの状態になります。

ツールチェーンを含まない、リリース済みのバイナリ：

```bash
curl -fsSL https://raw.githubusercontent.com/Kwik-Dev/kwik5-CLI/main/install.sh | sh
```

## `kwik5-plugin` — パッカー経由で

プラグインリポジトリ自体にはビルドは含まれていません。シミュレーターが読み込むのはLuaです。tarballは `kwik5-plugin_build` によってビルドされます。その際、 `lua/plugin`（ローカルのプラグインチェックアウトへのシンボリックリンク）にソースコードがあることが前提となります。

```bash
cd kwik5-plugin_build
ls -l lua/plugin                # → your kwik5-plugin checkout
./build.sh --no-upload
ls -l kwik5-plugin.tgz
```

`build.sh` が `lua/plugin` と `metadata.json` を `build/plugins/2017.3032/lua/lua_51/` にコピーし、コミットされた `bin/luac -s` を使用してすべての `.lua` をコンパイルした後、`kwik.lua metadata.lua kwik` を tar 形式でアーカイブします。その際、存在する場合は `resources/` と `version.txt` も含まれます。重要な詳細は以下の3点です：

- **`luac` 内の lustache `{{ }}` 構文を解析できないため、`lua/plugin/**/template/` はスキップされました。これらのファイルをコンパイルしたリリースでは、テンプレートが破損した状態で配布されることになります。**
- **`bin/luac`はMach-O x86_64バイナリです。** arm64のMacではRosetta経由で動作します。同じディレクトリには`bin/luac.exe`も同梱されているため、リリースワークフローはWindows上で実行されます。
- **`--no-upload`は非常に重要です。** これがないと、スクリプトは`.env`のパーソナル・トークンを使用して、最新の`kwik5-project-template`リリースにターボールをPOSTしてしまいます。CIはそのパスを使用しません。CIは`--no-upload`を使用し、自らターボールを公開します。

`version.txt`は、`version=`と`requires.cli=`のフロアを合わせた、tarball自体の識別子です。コミットされた値は`0.0.0-dev`ですが、リリースワークフローによって、公開時のタグでその行が上書きされます。

## `kwik5-exporter`

`plugin/kwik/base-proj/` は**自動生成され、gitignored に設定されています**（約 67 MiB、658 ファイル）。新規にクローンした場合は、まず最初に 2 つのコピー用スクリプトを実行する必要があります。

```bash
cd kwik5-exporter
bun install                 # postinstall runs patch-package — patches/react-uxp-spectrum+0.1.10.patch
./copy_photoshop.sh         # template Photoshop/{book,icon} → plugin/kwik/base-proj/Photoshop
./copy_solar2d.sh           # template Solar2D/* + the resource template → plugin/kwik/base-proj/Solar2D
bun run build               # prebuild checks base-proj exists, then webpack → dist/
bun run test:exporter       # the headless protocol tests
```

コピー用スクリプトは、`kwik5-project-template`（デフォルトでは`~/GitHub/kwik5-project-template`）のシブリング・チェックアウトを読み取ります。`KWIK5_TEMPLATE_DIR`、`KWIK5_TEMPLATE_SOLAR2D`、または`KWIK5_TEMPLATE_RESOURCE_DIR`を使用して上書きできます。`base-proj/` が存在しない場合、`bun run build` は `scripts/check-base-proj.mjs` で停止します。`webpack` を直接実行すると、インストールは正常に完了するものの、最初の `kwik new` で失敗するバンドルが出力される可能性があります。

パネルを試すには、Adobe UXP Developer Toolで`dist/manifest.json`をロード（**Add Plugin → Load**）してから、**Plugins ▸ Kwik Exporter**を選択してください。ユーザーが実際に受け取る内容を確認するには、UDTの**Package**アクションを使用します。リポジトリ内にパッカーは含まれていません。また、チェックアウトのルートにある`com.kwiksher.kwik5.exporter_PS.ccx`は`src/exporter/`より前のバージョンであるため、こちらはインストールしないでください。

## `kwik5-document` — 本マニュアル

```bash
hugo server                     # → http://localhost:1313/
hugo --minify                   # → public/
python3 scripts/check-docs.py   # tables that render as pipes, and links that go nowhere
```

このテーマは `go.mod` にピン留めされた Hugo モジュールであるため、ビルド時に `hugo` によって解決されます。最初のビルドにはネットワーク接続が必要ですが、それ以降のビルドでは不要です。ビルド後に URL を書き換えないでください。Relearn の検索インデックス、アセットのフィンガープリント、および前後のナビゲーションはすべて、コマンドラインから渡される `baseURL` に基づいています。

```bash
hugo --minify --baseURL https://kwiksher.github.io/kwik5docs/
hugo --minify --baseURL https://kwiksher.com/cloud-sandbox/reference/
```

`scripts/check-docs.py`は唯一のリンターです。このリンターは、(1) 区切り行が不足している、または幅が正しくないMarkdownテーブル、および (2) ファイルが存在しない内部リンク（ディレクトリリンクを`_index.md`として解決する場合を含む）を報告します。既知のリンク切れは無視されるのではなく`scripts/link-baseline.txt`に記録されるため、チェックは新しい問題が発生したときのみ失敗します。リンクを修正するには、該当する行を削除してください。

## `kwik5-guides` — ランディングページと`/guides`

```bash
cd kwik5-guides/guides
hugo server                     # → http://localhost:1313/
hugo                            # → guides/public/
```

テーマもHugoモジュールも不要で、ビルド時にネットワーク接続も必要ありません。`docs/guides/*.md`はサイトにマウントされるため、コピーされることはありません。そのため、ページを編集するだけでサイト全体に反映されます。

## サンプルブック

3つのリポジトリがありますが、それぞれソースとアプリの関係性は異なります。いずれのリポジトリも、アーティファクトを生成するビルドは含まれておらず、リリースチャネルでもありません。

### `kwik5-sample-books` — リファレンス用チェックアウト

`Photoshop/book`（および`.psd`）と`Solar2D/App/book`、そしてそれらを取り巻くシェルスクリプトです。これはCLIのリファレンス・ゲート付きスペックが読み取るもので、`~/GitHub/kwik5-sample-books`が存在しない場合は、そのスペックの読み込みがスキップされます（CI環境ではこれに該当します）。これを実行するための生成物は何もありません。Simulatorで`Solar2D/main.lua`を開いてください。

### `kwikTheCat` — 出版されたブック

12ページの絵本（猫が釣りをする物語。魚や釣り針をリズムよくタップすることで物語が進み、最後のページはタッチで色付けできます） `Photoshop/kwikTheCat` はレイヤー構造のブックを保持し、`Solar2D/App/kwikTheCat` は書き出されるコードです。ツリーには `main.lua`、`config.lua`、`build.settings` の `dev` および `prod` バリアントが含まれています。コンパイルの必要はないため、ビルドは Simulator 上で `kwik run` として行い、ストア向けのビルドには `prod` バリアントの Solar2D ビルドを使用します。

### `biscuit-comes-home` — テキストから生成されたブック

ビルドプロセスがパイプラインとして構築されている単一のリポジトリです。Fountain形式の脚本のみが唯一の作成ソースとなり、それがページごとのモデルやレイヤー仕様へと展開され、最終的にPhotoshopドキュメントとSolar2D Luaの両方へと書き出されます。

```text
Scripts/book.fountain
  → Photoshop/biscuit/<page>/page.model.md      prompts, subject_ids, provenance
  → Photoshop/biscuit/<page>/page.layers.yaml   the layer stack, in PSD pixels
  → page.psd + png/<layer>.png                  Photoshop track
  → Solar2D/App/biscuit/components/<page>/layers/*.lua   build artefact
  → Solar2D/App/biscuit/assets/images/          installed assets, md5-gated
```

```bash
uv venv .venv && uv pip install --python .venv/bin/python pyyaml pillow psd-tools

Scripts/build_book.sh            # rebuild everything from Scripts/book.fountain
Scripts/build_book.sh --check    # verify only; non-zero exit on any drift
```

アート生成には、Castの被写体がページの後方に配置された状態で、`http://127.0.0.1:5055`上でGuaardvarkを実行しておく必要があります。それ以降の工程はすべて決定論的です。`page.psd`、`png/`、出力されたSolar2Dアセット、および`.venv/`はすべて派生したものであり、gitには含まれていません。`build_book.sh`がこれらを再生成します。これにより、`--check`は古いツリーに対する差分ではなく、真のゲートとして機能します。その検証を行うために、以下の4つのチェックが行われます：`Scripts/asset_gate.py`（インストールされたすべてのレイヤー画像がソースのmd5と一致すること）、`Scripts/overscan_check.py`（ブリードはより大きなソースのクロップであり、ミラーリングされた列が存在しないこと）、`Scripts/frame_proof.py`（レイヤーが1920×1280のフレーム内に収まっていること）、および`kwik asset check`です。

## Solar2D ネイティブプラグイン2種

どちらも Kwik パネルやプラグインの tarball には含まれていません。これらは通常の Solar2D プラグインです。ブック内でプラグインが必要な場合は `build.settings` で宣言し、Solar2D がプラグインをインストールするのと同じ方法でインストールします。

### `Solar2D-Graphics-Extensions`

`plugin.gfxe`は、`resvg`を介したSVG 1.1/2.0、アニメーションWEBP、QOI、PNG、JPEGのデコード機能に加え、スケーラブルな画像をテクスチャやマスクとして使用する方法をランタイムに学習させます。

```bash
cd Solar2D-Graphics-Extensions/mac
./build.sh                 # Xcode project → plugin_gfxe.dylib
./build_resvg_mac.sh       # the Rust side (resvg); needs a Rust toolchain
./setup_directories.sh     # the layout the build expects
```

開始前に知っておくべき3つの事項：

- **デフォルトブランチは `dev_apple` であり、`main` ではありません。** `master` はその隣にあります。詳細は `dev_apple` をご確認ください。
- **ビルド済みの `mac/plugin_gfxe.dylib` がコミットされている**ため、CやRustをビルドすることなく、macOS側を動作させることができます。
- **macOSとiOSはまだ開発途上の状態です。** リポジトリのREADMEでも、macOSおよびiOS向けにプラグインをビルドするための支援が求められています。`resvg`は存在せず、`linux`は欠落しています。現在、Androidとwin32のツリーが完成している状態です。APIドキュメントと実行可能なサンプルプロジェクトは`Corona/`に用意されています。

### `plugin_movie`

`plugin.movie`はOgg Theoraファイルを再生し、それらを`CoronaExternalTexture`にレンダリングします。これにより、オーディオの同期を保ちながら、ビデオで`ShapeObject`や`ImageRect`を埋め尽くしたり、ループ再生させたりすることが可能です。これは`Kwik-Dev`組織による`ANSH3LL/plugin_movie`のフォークであり、このフォークによってCIが追加されました。

厄介な依存関係として**Corona Native SDK**があります。通常、Corona/Solar2Dのプラグインをビルドするには、Simulatorがインストールするディレクトリツリー（`$HOME/Library/Application Support/Corona/Native`、またはWindowsでは`%CORONA_ROOT%`）が必要ですが、これらは再配布できません。`ci/corona-native.sh`では、代わりにパブリックソースから`CORONA_ROOT`形式のツリーを用意しています。これには、特定のSolar2DコミットにおけるプラグインAPIとLua 5.1のヘッダー、およびコミットされた`shared/generated/plugin_movie.c`を渡すための`lua2c`スタブが含まれます。プラグインがリンクするその他の要素はすべて同梱されています：`macosxlibs/`、`win32libs/`、`android/corona-libs/`、`android/jni/`（ABIごとに1ディレクトリ）、`libraries/`（libogg、libvorbis、libtheora）、および`shared/include/`。

```bash
ci/corona-native.sh "$PWD/.ci/corona-native"          # provision CORONA_ROOT (~15 files)

CORONA_ROOT="$PWD/.ci/corona-native" bash mac/build.sh "$PWD/dist/mac"
CORONA_ROOT="$PWD/.ci/corona-native" bash ios/build.sh "$PWD/dist/ios"

ANDROID_NDK_HOME="$HOME/Library/Android/sdk/ndk/27.0.12077973" \
CORONA_NATIVE="$PWD/.ci/corona-native" bash ci/build-android.sh "$PWD/dist/android"

pwsh ci/build-windows.ps1 -CoronaRoot "$PWD/.ci/corona-native" -OutDir "$PWD/dist/win32"
```

`dist/`、`.ci/`、および`android/libs/`はgitignoredされています。注意点が2つあります：

- `shared/plugin_movie.lua`が変更された場合、`shared/generated/plugin_movie.c`は手動で再生成する必要があります。コミットされているC言語のコードは`lua2c`が出力するものですが、`lua2c`の実行にはシミュレーターのインストールに含まれる32ビットのLuaが必要であるため、CIやスタブのプロビジョニングでは実行できません。Luaファイルを編集し、CoronaまたはSolar2Dがインストールされているマシンで再生成して、両方をコミットしてください。そうしないと、ビルドのたびに古いグルーコードが静かに同梱され続けてしまいます。
- WindowsのDLLにはCoronaのインポートライブラリが必要です。`win32/Plugin.vcxproj`は`$(CORONA_ROOT)\Corona\win\lib\*.lib`をリンクしますが、これらはシミュレーターにのみ同梱されているため、これらがないと3つの翻訳単位すべてがコンパイルチェック（`msbuild /t:ClCompile`）されるだけで、何もリンクされません。

## コンパイルが一切行われない環境

**`kwik5-project-template`** はスケルトン（骨組み）に過ぎません。`git clone` して読み解く必要があります。そのリリースはタグであり、`version.txt` であり、GitHub のソースアーカイブでもあります。プロジェクトに必要な `.ccx` や tarball は、それらを構築する 2 つのリポジトリから生成されます。

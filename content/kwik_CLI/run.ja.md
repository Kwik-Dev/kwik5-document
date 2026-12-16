---
title: "プロジェクトの実行"
chapter: true
weight: 17
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 95b0d35d6de8ca3f
translated_at: "2026-12-16"
---

```bash
$K doctor MyBook ; echo "exit=$?"        # all ok, exit 0
$K update MyBook --dry-run               # show the plan, write nothing, exit 0
$K update MyBook                         # idempotent: "modules are up to date (20260518-1743)"
$K update MyBook --exporter              # also refresh the .ccx
$K run MyBook ; echo "exit=$?"
```

## `run` の起動方法

```text
"<simulator>" -no-console YES <path>/Solar2D/main.lua
```

> Windowsでは、CLIはWSL内で実行され、*Windows* シミュレーターを制御します。そのため、起動コマンド、パスの形式、およびフラグが異なります。Windows環境での実行についてデバッグを行う前に、[Windows (WSL)]({{% relref "/kwik_CLI/windows_wsl" %}}) を必ずご確認ください。

`-no-console YES`はGUIウィンドウではなくstdoutに`print()`を送信するため、以下のログのように出力をキャプチャすることが可能です。

`kwik run` は、シミュレーターの起動と同時に終了し、シミュレーターの出力をプロジェクト内の固定パスに書き込みます。

```text
<project>/.kwik/logs/simulator.log
```

Simulator内でKwikエディタが読み込まれ、**Skins**メニューに`KwikEditorLandscape`、`KwikEditorLandscape2x`、`KwikEditorPortrait`、`KwikEditorPortrait2x`が表示される必要があります。

### 3つのモード

| モード | 出力先 | 戻り値 |
|---|---|---|
| デフォルト | `.kwik/logs/simulator.log` | すぐに |
| `--follow` | ターミナルへの出力と、同じログの保存（tee）を同時に行います | シミュレーターを終了したとき |
| `--console` | シミュレーター独自のGUIコンソールウィンドウ | すぐに |

コーディングエージェントがプロジェクトを起動してログを読み取ることが可能です。パスは固定されているため、探索や出力からの解析を行う必要はありません。

```bash
$K run MyBook
cat MyBook/.kwik/logs/simulator.log
```

ライブ視聴が可能です：

```bash
$K run MyBook --follow      # streams to the terminal; Ctrl-C detaches
# or
$K run MyBook && tail -f MyBook/.kwik/logs/simulator.log
```

Ctrl-C を押しても `--follow` は動作を継続します。CLI がデタッチされるだけで、Simulator は実行されたままとなります。`--console` は Simulator のウィンドウに直接出力されるため、このモードではログがほとんど空の状態になる点にご注意ください。ログは実行のたびに上書き（追記ではなく）され、`.kwik/logs/` はプロジェクトの `.gitignore` に追加されるため、実行によって `git status` が汚れることはありません。

> `run` が返された瞬間にログファイルは存在していますが、子プロセスの最初の出力は少し後に書き込まれます。そのため、少し待機してから読み込むか、ファイルが空であることを失敗と決めつけずに、コンテンツが出力されるまでポーリングを行ってください。

### プリフライト

起動前に、`run` は以下の順序でチェックを行います：

- プロジェクトが有効（manifestが存在する）場合 → それ以外は終了コード9で終了
- `Solar2D/main.lua`が存在します
- `Solar2D/lua_modules/kwiksher/kwik.lua`が存在する場合 → それ以外は拒否し、`kwik update`を提案します（これを行わないと、`env.lua`自身のインストーラープロンプトでエラーが発生します）
- シミュレーターが見つかりました。見つからない場合は、試行した探索パスを表示して終了コード7で終了します。

### `run` フラグ

```text
--solar2d <path>   --console   --follow   --log-file <path>
--editor   --scale <1x|2x>   --skin <name>   --singleton
--refresh <on|off>   --open-log   --no-activate   --http-server
--mode <debug|dev|prod>
```

## エディターモード (`--editor`)

デフォルトの状態は、あえて最小限の構成にしています。プロジェクトの `main.lua` でシミュレーターを起動するだけで、それ以外の処理は行いません。ブック開発にはより多くの機能が必要ですが、サンプルブックの `startSolar2D.command` にはすでにそのワークフローが組み込まれています。そのため、`--editor` では新しいワークフローを構築するのではなく、そのワークフローを再現しています。

```bash
$K run MyBook --editor --scale 2x      # KwikEditorLandscape2x, main.lua scale set to 2
$K run MyBook --editor --singleton     # stop running Simulators first
$K run MyBook --editor --refresh off   # disable relaunch-on-resource-change
$K run MyBook --editor --follow        # the foreground variant, streamed + logged
$K run MyBook --editor --open-log      # open the log in VS Code when it starts
```

| 機能について | フラグ |
|---|---|
| `defaults write …relaunchSimulatorOptionForResourceChangeNotification -int 1\|2` | `--refresh on` (デフォルト) / `--refresh off` |
| `-scale 1x`/`2x` → skin `KwikEditorLandscape` / `KwikEditorLandscape2x` | `--scale` (デフォルトの`1x`) |
| `Solar2D/main.lua` 内の最初の `scale = N` を修正します | `--scale`によって示唆されています |
| `pgrep` + `kill` によるシミュレーターの実行 | `--singleton` |
| `-skin <skin>`で起動します | 暗黙の |
| `osascript` をクリックすると、シミュレーターが最前面に表示されます | デフォルトでオンになっています。スキップするには `--no-activate` を押してください。 |
| `code "$LOG"` | `--open-log` (オプトイン) |

ご利用前に知っておきたい3つのポイント：

- スケールが異なる場合は、追跡対象のファイルである `Solar2D/main.lua` を編集するため、`git status` にその変更が反映されます。この処理は冪等（べきとう）であり、スケールが同じであれば書き込みは行われません。
- **`--refresh` はプロジェクト設定ではなく、macOS 全体のデフォルト設定を書き込みます。
- **`--singleton` は、このマシン上の Simulator プロセス（コマンドラインが Simulator バイナリと一致するもののみ）を終了します。**

`--scale`は`--editor`を意味します。`--skin`は単体でも動作するため、ワークフローの他の部分を使わずに、単独の実行でスキンを取り込むことができます。ログのパスはスクリプトの`tmp.log`ではなく`.kwik/logs/simulator.log`になります。ツールがその名前を必要とする場合は、`--log-file tmp.log`を渡してください。

### `--http-server`

ライブコマンド — [`kwik interact`]({{% relref "/kwik_CLI/interact" %}})、[`kwik screenshot`]({{% relref "/kwik_CLI/screenshot" %}})、[`kwik record`]({{% relref "/kwik_CLI/record" %}}) および `kwik editor` のライブ行 — を使用するには、テンプレートに同梱されている Simulator の HTTP サーバーが必要です。

`--http-server`は、起動前に`Solar2D/main.lua`内の最初の`httpServer = <bool>`を`true`に反転させます：

```bash
$K run MyBook --http-server          # then interact/screenshot work without a hand edit
$K run MyBook --editor --http-server # composes with the editor workflow
```

プロジェクトの編集を行うため、実行は要求された時のみ行われます。また、**idempotent**（2回目以降の実行では何も書き込まれません）であり、`main.lua`の状態で`httpServer = <bool>`の割り当てがない場合は、エンドポイントに到達できないまま静かに起動するのではなく、エラーとして終了（exit 3）します。

このテンプレートの `Solar2D/main.lua` には `scale = N` がちょうど1つ含まれているため、スクリプトの「最初のマッチ」というセマンティクスは、実用上曖昧ではありません。`main.lua` が含まれていないプロジェクトの場合、何も行わずに終了するのではなく、明確なメッセージが表示されてエラーとなります。

### `--mode`

このテンプレートの `Scripts/toggle_mode.command` (mac) と `toogle_mode.bat` (win) は、**2つのファイル**を編集することで、開発環境とプロダクション環境の間でブックを反転させます。これら2つは必ずセットで移動させる必要があります。アダプティブ・コンテンツ・スケールにおけるプロダクション・ブックはプロダクション・レイアウトではなく、レターボックス内のアダプティブなものは開発用ではありません。`--mode` は、1つのフラグとしてのそのペアです：

| `--mode` | `Solar2D/main.lua`内の`env.mode` | `Solar2D/config.lua`内の`scale` |
| --- | --- | --- |
| `debug` | `debug` | `adaptive` |
| `dev` | `development` | `adaptive` |
| `prod` | `production` | `letterbox` |

```bash
$K run MyBook --mode prod            # env.mode="production" + config.lua scale="letterbox"
$K run MyBook --mode dev --editor    # back to development, adaptive, in the editor
$K run MyBook --mode prod --follow   # look at the production build, streamed
```

`env.mode` の実際の内容が `--mode production` や `--mode development` であるため、長い名前も受け付けられます。

知っておくべき4つのポイント：

- **2つのファイルが揃っているか、あるいはどちらも存在しないかのどちらかです。** 両方のファイルは、書き込みが行われる前に読み込みと検証が行われます。そのため、`config.lua`に`scale = "…"`が含まれていないプロジェクトであっても、中途半端な状態になるのではなく、既存の`main.lua`が保持されます（exit 3）。
- **行ベースのアンカー方式を採用しています。** 指定されたフィールドで*始まる*行のみが変更されるため、テンプレート内のコメントアウトされた代替案（`-- env.mode = "production"`, `-- scale = "letterbox"`）はそのまま保持されます。該当する行が存在しないファイル、または2行以上存在するファイルは、どの行が適用されるか判断できないため、エラーとして拒否されます。
- **この操作は冪等（べきとう）です。** 同じモードを2回実行しても何も書き込まれないため、スクリプト内に `kwik run --mode dev` を記述しても、実行のたびにツリーが汚染されることはありません。
- **追跡対象のファイルを編集する**ため、`git status`には`Solar2D/main.lua`と`Solar2D/config.lua`が表示されます。ここが重要なポイントです。このモードは、シミュレーターが保持するフラグではなく、ブックと共にコミットされるブック自体のプロパティなのです。

モードのスペルミスは使用エラー（exit 1）として扱われ、書き込み処理が開始される前に拒否されます。

## スペックを実行中

```bash
$K test                      # the recipes in test/specs/ and the internal specs
$K test test/e2e             # the end-to-end suite (needs a real Simulator)
$K test --dir <path>         # a specific directory
$K test --verbose            # per-case output
$K test --json               # machine-readable results
$K test --lunatest <path>    # an explicit lunatest library
```

`kwik test` は、バイナリ内でスペックをヘッドレスで実行します。デフォルトのディレクトリ（`test/specs`、次に `test/internal`）内、または指定されたファイルや `--dir` の下にある `*_spec.lua` を再帰的に探索し、各スペックのディレクトリを `package.path` に配置します。失敗した場合は終了ステータス 1 を返します。

テストには3つのレイヤーがあります：

| レイヤー | どこで | 製品概要 |
|---|---|---|
| レシピ | `test/specs/` | リファレンスサンプルブック（`animation`、`interaction`）をエンドツーエンドで再現するテストスイート |
| **内部** | `test/internal/` | リファレンスブックを参照することなく、CLI独自のコントラクト（引数、help、interact `--dry-run`、アセットリーダー）を使用できます |
| **e2e** | `test/e2e/` | 本物のシミュレーターです。デフォルトのスキャンには意図的に**含まれていません**。`kwik test test/e2e` を使用して実行してください。 |

Goのユニットテストおよびコントラクトテストは、`go test ./...`（embed, scaffold, interact, screenshot, image）として分離されています。`KWIK_SAMPLE_BOOKS`を設定した状態で、サンプルブックに対するアサーションを行うリファレンスレシピを実行してください。なお、この設定がない場合でも、テストスイートは問題なくスキップされます。

## プロジェクトの更新

```bash
$K update MyBook --dry-run               # show the plan, write nothing, exit 0
$K update MyBook                         # idempotent; rewrites the manifest
$K update MyBook --exporter              # also re-downloads the .ccx into UXP/
```

`kwik update` はプロジェクトの検証を行った後、**ネイティブインストーラー** ([Utilities]({{% relref "/kwik_CLI/utilities" %}})) を実行します。これにより、リリースの解決、アセットの sha256 検証、`Solar2D/lua_modules/kwiksher` の入れ替え、Simulator スキンのインストール、および `plugin.digest` の記録が行われます。また、`--exporter` は `.ccx` を `UXP/` へ再ダウンロードし、マニフェストには実行前後のサマリー（`plugin 20260513-1931 → …`）が書き込まれます。

`--tag <tag>`、`--force`、および`--no-skins`はネイティブのインストーラーに由来します。削除された`--installer`は無視されているのではなく、**使用上の誤り**です。`--dry-run`は何も書き込まず、解決も行いません。`kwik install --dry-run`はリリースを検索してダイジェストを表示するプレビューです。

## 次へ

- [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}})
- [内部構造]({{% relref "/kwik_CLI/internals" %}})

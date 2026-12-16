---
title: "設定ファイル"
weight: 23
translation: machine
translated_model: gemma4:26b-mlx
source_hash: f309af145938536f
translated_at: "2026-12-16"
---

`kwik`にはインタラクティブな設定や `kwik config` コマンドはありません。すべての情報はファイルに保存されており、プロジェクト用が2つ、エキスポーター用が2つの計4つのファイルで構成されています。

| ファイル | 居住地 | 〜に属しています |
| --- | --- | --- |
| `.kwik/project.json` | プロジェクト | `kwik` — マニフェストファイルであり、ディレクトリをプロジェクトとして定義する唯一のファイルです |
| `cloud.json`, `jobs.json` | すべてのプロジェクトの外部にあるサポートディレクトリ | `kwik cloud` — ライセンスキー、エンドポイント、およびこのマシンから送信されたジョブ |
| `kwikconfig.json` | PSDフォルダ | Kwik Exporter — 対象となるPSDファイルと、Solar2Dプロジェクトの出力先について ([エクスポート機能]({{% relref "/kwik_CLI/exporter" %}})) |
| `kwik.json` | パネル独自のUXPデータフォルダ | Kwik Exporter — スタートアップ時に開くプロジェクトの選択 |

## `.kwik/project.json`

manifest.json がその役割を担います。`kwik new` が書き込み、`kwik doctor` が読み取ります。また、「何がピン留めされているか」を確認する必要があるすべてのコマンドは、このファイルを経由します。manifest.json が存在しないディレクトリはプロジェクトとはみなされず、`kwik` は推測して動作するのではなく、終了コード **9** を返してその旨を伝えます。

`kwik new` ファイルが（バージョン 0.1.0）を書き込みました。パス以外の内容は以下の通りです：

```json
{
  "manifestVersion": 2,
  "project": "my-book",
  "cli": "0.1.0",
  "createdAt": "2026-12-04T03:48:50Z",
  "updatedAt": "2026-12-04T03:48:50Z",
  "template": {
    "repo": "Kwik-Dev/kwik5-project-template",
    "ref": "develop",
    "commit": "a7a8df5d0d41b0a4a281f833c608ae8ae91748d2",
    "url": "https://github.com/Kwik-Dev/kwik5-project-template.git"
  },
  "plugin": {
    "repo": "Kwik-Dev/kwik5-plugin",
    "tag": "20261127-1200",
    "digest": "e7b447e3cc7d1cf5db10bc6bdf4fdc1ddc47e76a659b6045452542082f99de39",
    "installedAt": "2026-12-04T03:48:48Z"
  },
  "exporter": { "file": "UXP/com.kwiksher.kwik5.exporter_PS.ccx" },
  "solar2d": {
    "path": "/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator",
    "log": ".kwik/logs/simulator.log"
  }
}
```

| フィールド | 意味 |
| --- | --- |
| `manifestVersion` | 形状について。**2** が現在の状態です。**1** のファイルは読み込み時にメモリ内で移行され、次に保存コマンドが実行された際に **2** として書き戻されます。 |
| `project` | プロジェクト名は、`kwik new`として付けられました |
| `cli` | 最後にこのファイルを書き込んだ `kwik` のバージョン |
| `template` | クローンした `kwik new` のコミットを、`kwik update` が意図的に進められるようにします。 |
| `plugin` | インストールされた Solar2D plugin の情報：リポジトリ、タグ、展開されたファイルの**ダイジェスト**、およびインストール日時 |
| `exporter` | `.ccx`が`UXP/`に配置されています。ピンのように固定するのではなく、パネルをダブルクリックすることでインストールできます。 |
| `solar2d` | シミュレーターのパスとログの出力先について。パスは「記憶」されるものであり、必須ではありません。解決プロセスは `--solar2d` → `KWIK_SOLAR2D_PATH` → このフィールド → プラットフォームのデフォルトという順序で行われ、もし記憶されているパスが存在しない場合は、エラーにならずに次のステップへと進みます。 |
| `createdAt`, `updatedAt` | UTC、秒単位の精度、保存時に書き込み |

**新しいマニフェストは解釈されず、拒否されます。** バイナリが理解できない `manifestVersion` よりも高いバージョルのファイルが存在する場合、*"upgrade the CLI"* というメッセージと共に終了コード **9** で終了します。これに対処しない場合、誤ったバージョンによって書き込まれたプロジェクトにおいて、ピン留めが静かに失われる可能性があります。

**読み取り操作によって書き込みが行われることはありません。** `kwik run`、`kwik doctor`、および`kwik version`は、ファイルを参照しただけで追跡対象のファイルを変更（dirty状態に）することはありません。そのため、v1からv2への移行はメモリ上で行われ、次に保存コマンドが実行された際に初めて永続化されます。

`.kwik/` 以外のすべての要素は生成されますが、ツリーには含まれません。具体的には、`logs/`（シミュレーターの出力である `.kwik/logs/simulator.log`）、`exporter/`（パネルのメールボックス）、`scenes/`（`kwik cloud` が送信するもの）、そして約25 MBの `UXP/*.ccx` バンドルです。

> **既知の問題（0.1.0で確認済み）:** プロジェクトテンプレートの `.gitignore` には `.kwik/` が含まれています。これはマニフェストと生成されたファイルを無視するため、新しい `kwik new` を作成しても `.kwik/project.json` はコミットされません。CLIやガイドではプロジェクトの一部として扱われていますが、その対象が生成されたサブディレクトリだけに絞り込まれるまでは、リポジトリにピンを残したい場合は `git add -f .kwik/project.json` を行ってください。

## `cloud.json`と、その隣にある`jobs.json`

クラウドクライアントの状態：ライセンスキー、所属するエンドポイント、および保存日時。ファイルは `chmod 600` です。ディレクトリは通常の `mkdir -p` の権限で作成されるため、キーは自身のモードによってのみ保護されます。

| OS | ディレクトリ |
| --- | --- |
| macOS | `~/Library/Application Support/kwik/` |
| Linux, Windows | `~/.config/kwik/`、または`$XDG_CONFIG_HOME/kwik/` |

`KWIK_HOME` はディレクトリを直接上書きします。これは、CIジョブやセカンドプロファイルが必要とする唯一の変数です。

```json
{
  "key": "polar_…",
  "endpoint": "https://kwik5-cloud-api-stage.kwiksher.workers.dev",
  "saved_at": "2026-12-03T09:12:44Z"
}
```

`kwik cloud login` はパスを書き込み、表示します。`kwik cloud logout` は中身を空にして削除します。`kwik cloud status` はエンドポイントとキーのフィンガープリントを表示しますが、キーそのものは決して表示しません。マシン上の他のプロセスがこれを読み取ることはなく、また、意図的にプロジェクト内には配置されていません。`.kwik/` は、ユーザーがコミットするディレクトリです。

### キーの入力

`kwik cloud login` は、echo off の状態でターミナル上でキーの入力を求めます。これにより、スクロールバックや画面録画に残ることはありません。このプロンプトはシェルヘルパーではなく、CLIプロセス自体（`charmbracelet/x/term` 上の `kwik.prompt_secret`）に属しているため、ターミナル、エディタのターミナルペイン、TUI のいずれにおいても同様の動作となります。

stdinがターミナルではない場合（パイプ、CIジョブ、エージェントなど）、プロンプトは入力を読み取ることができません。その際、空のキーを返すのではなく、代わりにどのフラグを使用すべきかを表示します。

```
kwik: stdin is not a terminal — pipe the key instead: kwik cloud login --key-stdin
```

`--key-stdin` は標準入力から1行読み込みます：

```bash
pbpaste | kwik cloud login --key-stdin             # macOS: from the clipboard, never argv
printf '%s\n' "$KWIK_KEY" | kwik cloud login --key-stdin
kwik cloud login --key-stdin < /run/secrets/kwik   # a mounted secret
```

あえて**意図的に** `kwik cloud login <key>` 形式を排除しています。引数がシェルの履歴や、マシン上の全ユーザーの `ps` に残ってしまうのを防ぐためです。これらはライセンスキーが絶対に記録されてはならない2つの場所です。

`login`は、書き込みを行う**前**に`GET /v1/credits`に対してキーの検証を行います。そのため、キーが拒否された場合は、以前の`cloud.json`と古いキーがそのままの状態に保持されます。キーが拒否されたのではなく、*サービス*が応答できない場合は、`login`にその旨が表示されます。詳細は[ライセンスサービスが混雑している場合]({{% relref "/kwik_CLI/troubleshooting" %}}#when-the-licence-service-is-busy)を参照してください。

### `kwik cloud logout`でできないこと

これはローカルの `rm` に過ぎません。これをキーの終端として扱う前に、その点をご理解いただく必要があります。

| `kwik cloud logout`の後 | 動作の仕組み |
| --- | --- |
| `cloud.json` | まず最初に `{}` をブランク処理してからリンクを解除しているため、キーが古いファイルに残ることはありません。 |
| `jobs.json`, `keys/device.json` | **注意：** デバイスキーはシールのキーであり、アカウントのキーではありません。 |
| ライセンスキーそのもの | PolarおよびWorkerでは**引き続き有効**です。ログアウトは権限の取り消しを意味しません。 |
| `kwik cloud status` | 終了コード **3**：「サインインされていません」 |

- ログアウトしたキーであっても、その使用を止めることはできません。バックアップやスクリーンショット、あるいは別のデバイスにコピーが残っている限り、そのキーを使ってクレジットの購入が続いてしまいます。もしキーが漏洩した場合は、まず[クレジットのページ](https://kwiksher.com/cloud/credits/)でキーを再発行し、新しいキーを `kwik cloud login` してください。その上で `kwik cloud credits` を確認してください。まず最初にキーを更新（ローテーション）することが、不正な支出を防ぐ唯一の方法です。
- **`KWIK_HOME` は、ログアウト時にどのファイルをクリアするかを決定します。** これを設定すると、ログアウト時に `$KWIK_HOME/cloud.json` が削除され、デフォルトのプロファイルのキーは元の位置に保持されます。そのため、2つ目のプロファイルを使用してローカルサーバーでのテストを安全に行うことができます。
- マシンはログイン状態のままでも、特定のプロフィールのみをサインアウトできます。ログアウト後に `kwik cloud status` が失敗したとしても、それは*その*ディレクトリに関する証明に過ぎません。TUIのクラウドペインや、異なる `KWIK_HOME` を持つシェルは、それぞれ独自の `cloud.json` を解決します。
- **`rm`も同様です。** ファイルを手動で削除してください（パスについては上記の表を参照）。そうすることで`status`も同様に動作します。

## 環境変数 `kwik` の読み込み

| 変数 | 変更内容 |
| --- | --- |
| `KWIK_HOME` | 上記のサポートディレクトリにより、シェル一つの中に、もう一つの完全なアイデンティティを収めることができます。 |
| `KWIK_CLOUD_URL` | 保存されているエンドポイントを上書きして、このシェルのクラウドエンドポイントを設定します（末尾のスラッシュは削除されているため、形式の不一致は発生しません）。 |
| `KWIK_SOLAR2D_PATH` | 解像度の順序で2番目のシミュレーター |
| `KWIK_NO_DOWNLOADS=1` | `kwik setup` は *skip* として扱われます：フラグの設定に関わらず、何もインストールされません。 |
| `KWIK_FEED_URL` | アップデートフィード（`versions.json`）の読み取り先 — ミラー、またはテストサーバー |
| `KWIK_UXP_PLUGINS_STORAGE` | プラットフォームのデフォルト設定が正しくない場合、PhotoshopがUXPプラグインを保存する場所 |

`KWIK_INSTALL_DIR` はそのうちの一つではありません。`install.sh` は読み込みますが、CLI が読み込むことはありません。`KWIK_MODEL_DIR` と `HF_HOME` はウェイトメニューに属していますが、`kwik setup` にはまだ含まれていません。詳細は [ツールチェーンに関する `kwik setup` の質問]({{% relref "/oss/toolchain" %}}) を参照してください。

## ここには含まれていません

`book.yaml`は、CLIではなく*テンプレート*のファイル（キャンバス、キャスト、配置、アートディレクション）です。プロジェクトテンプレートにその詳細が記載されており、[Assets](https://kwiksher.com/cloud-sandbox/guides/11-assets/)ではパイプラインがどのようにそれを利用するかが示されています。`build.settings`と`config.lua`はSolar2Dのファイルであり、詳細は[Install & Setup]({{% relref "/introduction" %}})に記載されています。

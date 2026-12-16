---
title: "Windows (WSL)"
chapter: true
weight: 2
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 0728f311771aa61e
translated_at: "2026-12-16"
---

Windowsでは、Kwikは**WSL**上で動作します。PowerShellや `cmd.exe` は、CLIのサポート対象外のターミナルです。また、起動するシミュレーターは**Windows**版のSolar2D / Corona Simulatorとなります。WSL内にLinux版がインストールされている場合でも、そちらは使用されません。

このページには、使用するターミナル、バイナリ、シミュレーター、およびプロジェクトの保存場所といった、環境仕様のすべてが記載されています。

## ルール

|  | これを使用してください | これを使用しないでください |
|---|---|---|
| ターミナル | bashやzshなど、あらゆるWSL2シェルに対応 | PowerShell、`cmd.exe`、およびそのうちの1つを開くWindows Terminalプロファイル |
| CLI | WSL内にインストールされた**Linux**ビルド | Windows `kwik`向けの`.exe`ビルド |
| シミュレーター | WSLから起動した**Windows**版 Solar2D / Corona Simulator (`Corona Simulator.exe`) | **Linux** 版の Solar2D — snap `solar2d`, `/opt/Corona/Corona Simulator` |
| プロジェクト | Windowsのファイルシステム上で、`/mnt/c/…` | WSLファイルシステム内 (`/home/$USER/…`, `\\wsl$\…`) |

この組み合わせは一見奇妙に見えますが、意図的なものです。WSL上のLinux CLIが、*Windows*上のシミュレーターを制御します。シミュレーターがWindowsプログラムである理由は、PhotoshopやPSD、書き出されたテクスチャページがWindows上にあるためです。WSL内のLinuxシミュレーターでは異なるイメージパスを通じてレンダリングが行われ、Photoshopも隣接しておらず、PSDからブックへのパイプラインのテスト対象となるランタイムでもありません。

## WSL内にCLIをインストールする

```bash
curl -fsSL https://raw.githubusercontent.com/Kwik-Dev/kwik5-CLI/main/install.sh | sh
kwik version
kwik doctor
```

`install.sh`は`uname -s`によって決定されるため、WSL内には`kwik_<version>_linux_<arch>.tar.gz`がインストールされます。CLI自体のためにWindows側にインストールする必要はありません。バージョンの固定やディレクトリの指定については、[Installing kwik]({{% relref "/kwik_CLI/install" %}})を参照してください。

## Windows Simulatorに向けて実行してください

Discoveryの問題は、その逆です。CLIはLinuxビルドであるため、デフォルトの検索リストが*Linux*のものになっているからです。

```text
/snap/bin/solar2d
/var/lib/snapd/snap/bin/solar2d
~/.local/bin/solar2d
/opt/Corona/Corona Simulator
```

— つまり、このページで「使用しないでください」と明記されているバイナリそのものです。WSL環境ではSimulatorのパスを指定する必要があり、ソースは以下の順序で試行されます：

1. `--solar2d <path>`
2. `KWIK_SOLAR2D_PATH`
3. `.kwik/project.json` (`solar2d.path`) で記憶されたパス
4. プラットフォームのデフォルト設定（上記のLinuxリスト）

Windowsのインストーラーは32ビットであるため、64ビットの環境では`Program Files (x86)`にインストールされます。これを`~/.bashrc`に記述してください：

```bash
export KWIK_SOLAR2D_PATH="/mnt/c/Program Files (x86)/Corona Labs/Corona/Corona Simulator.exe"
```

実行ごと、またはプロジェクトごとに：

```bash
kwik run MyBook --solar2d "/mnt/c/Program Files (x86)/Corona Labs/Corona/Corona Simulator.exe"
kwik run MyBook && kwik doctor MyBook     # shows which candidate won
```

**default discovery** によって見つかったパスのみがマニフェストに書き込まれます。`--solar2d` と `KWIK_SOLAR2D_PATH` は実行ごとの選択肢として保持され、プロジェクトのデフォルトになることはありません。何も見つからなかった場合、`kwik doctor` は試行したすべての候補を表示します。これは、指定したパスが snap インストールであるかどうかを最も素早く確認する方法です。

## エクスポートパネル

同様の分割が `kwik exporter` にも適用されます。Photoshop は Windows プログラムであるため、CLI はディストリビューションの内部ではなく、境界を越えて 3 つの前提条件を解決します。

|  | WSLからの応答方法 |
|---|---|
| どのPhotoshopをご利用ですか？ | Windowsのインストールは`/mnt/c/Program Files/Adobe/Adobe Photoshop */Photoshop.exe`以下で行われ、新しいものから順に表示されます（`--path`と`KWIK_PHOTOSHOP_PATH`が依然として優勢です）。 |
| 実行中ですか？ | Windowsの`tasklist`ではなく`pgrep` — `pgrep`はWindowsのプロセスを検知できません。その結果、単に文字列が含まれているだけのWSLコマンドラインと一致してしまい、Photoshopが起動していないにもかかわらず、起動中であると誤って報告してしまいました。 |
| パネルデータの場所 | `cmd.exe`から`%APPDATA%`を取得し、`wslpath -u`で変換しました。変数およびWindowsのプロファイル名は、ディストリビューション内に存在しません。 |
| 開始しています | `kwik exporter launch`は、UNC作業ディレクトリを継承しないよう、ドライブのルートからinteropを介して`.exe`を実行します。 |

```text
$ kwik exporter status
==> project .
warn Photoshop is not running — /mnt/c/Program Files/Adobe/Adobe Photoshop 2027/Photoshop.exe
warn exporter panel is not connected (no plugin heartbeat in .kwik/exporter)
    open Photoshop and the Kwik Exporter panel (Window ▸ Extensions ▸ Kwik Exporter)
```

メールボックス自体が境界を越えることはありません。これはプロジェクト内のディレクトリ（`<project>/.kwik/exporter/outbox|inbox`）であり、両方のサイドから同じ `/mnt/c` パスを通じて読み取られます。詳細は [Photoshop exporter]({{% relref "/kwik_CLI/exporter" %}}) をご覧ください。

## プロジェクトの保存先

プロジェクトは`/mnt/c/…`未満に抑えてください。シミュレーターはWindowsプロセスとして動作します。これはWindowsのパスを経由して`Solar2D/main.lua`や画像、書き出されたPSDページを読み込み、エクスポート機能はPSDと同じ場所にファイルを出力します。WSLのファイルシステム内にあるプロジェクトは`\\wsl$\`の共有フォルダ経由でしかアクセスできず、テクスチャごとにネットワーク経由のような通信が発生します。そのため、Windows側のツール（Photoshop、エクスポート機能、Windowsのスタートメニューから起動したVS Codeなど）は、`git`がWSL内で見ているものとは異なるディレクトリを編集することになります。

`/mnt/c` において、残っている不一致はパスの *形式* のみです。以下の最初のギャップを参照してください。

### 具体的な場所

Windows環境では、ブックの保存先を1つに決めて統一することをお勧めします。推奨される2つの方法を紹介します：

| Windows | WSL (入力内容) | 〜に最適 |
|---|---|---|
| `C:\Users\<username>\Documents\Kwik` | `/mnt/c/Users/$USER/Documents/Kwik` | ブックが1つのフォルダのみで、それ以外には何も含まれていません |
| `C:\Users\<username>\GitHub` | `/mnt/c/Users/$USER/GitHub` | 他のリポジトリと並んで、ストーリーブックのバージョン管理が可能です |

`<username>`はWindowsのプロファイル名です。WSLの列では`$USER`となっており、これはシェルによって展開されます。そのため、これらのパスはそのままの記述であり、手動で置換する必要はありません。

どちらもユーザープロファイル内の通常のWindowsディレクトリであり、そこが重要なポイントです。Photoshop、エキスポーター、そしてSimulatorはダブルクリックでこれらを開き、WSLからも同じバイトデータとして認識されます。全体の構成は以下の通りです：

```bash
# in WSL
mkdir -p "/mnt/c/Users/$USER/Documents/Kwik"
cd "/mnt/c/Users/$USER/Documents/Kwik"
kwik new MyBook                     # creates ./MyBook here
kwik run MyBook                     # → C:\Users\<username>\Documents\Kwik\MyBook
```

`kwik new MyBook`は現在のディレクトリを基準に（または`--dir <path>`を指定して）`./MyBook`を作成します。そのため、`cd`したディレクトリが決定基準となります。サブディレクトリごとに1つのブックが作成され、ツリーは単なるgitリポジトリとして扱われます。WSL内の`~/.kwik/…`を除き、その外部には何も書き込まれません。

パス内で避けるべき3つの事項：

- **OneDriveにリダイレクトされている`Documents`フォルダ**。ほとんどのWindows 11環境では、`C:\Users\<username>\Documents`は実際には`C:\Users\<username>\OneDrive\Documents`になっています。フォルダ自体は存在し、見た目も正しく表示されますが、その結果、同期クライアントがPSDファイルやエクスポート出力に対してSimulatorと競合を起こしてしまいます。WSLで確認してみてください（リダイレクトされたフォルダはリンクとして表示されます）。もしリダイレクトされている場合は、代わりに`C:\Users\<username>\Kwik`や`C:\Users\<username>\GitHub`のような通常のフォルダを使用してください。

  ```bash
  ls -l /mnt/c/Users/$USER | grep Documents
  # drwxrwxrwx ... Documents -> OneDrive/Documents      ← redirected, avoid it
  ```
- **WSLファイルシステム** (`/home/$USER/…`、またはExplorerからは`\\wsl$\…`) — 上記を参照してください。
- **ネットワーク共有上のパス、または `C:\Program Files` の下にあるパス** — シミュレーターとエクスポート機能は PSD と同じ場所に書き込みを行いますが、どちらもその場所への書き込みは許可されていません。

スペースが含まれていても問題ありません。CLIがすべてのパスを引用符で囲むため、`C:\Users\John Smith\Documents\Kwik Books` も機能します。上の表は単に分かりやすく記載しているだけです。

## ここでの CLI の動作の違い

`kwik.platform().wsl` はスイッチです。`WSL_DISTRO_NAME` / `WSL_INTEROP` およびカーネルのリリース文字列を読み取るため、同じディストリビューションのコンテナであっても、通常の Linux としてカウントされます。シミュレーターが Windows プログラムであることに起因して、以下の 4 点が変更されます。

| 何でしょうか？ | なぜ必要なのか |
|---|---|
| discovery は Windows Simulator **のみ**を検索します | snapや`/opt` Solar2Dは異なるランタイムであるため、フォールバックとしては提供されません。`Program Files (x86)`が最初にチェックされます。インストーラーは32ビットであるため、64ビットの環境には`Program Files`のコピーが存在しません。 |
| `-no-console` は**値なし**で動作します | Windows Simulatorでは、そこにある値をプロジェクトパス（`Simulator.cpp:260`）として読み取ってしまうため、macOSでの表記である`-no-console YES`が「プロジェクトの`YES`を開く」となってしまいます。 |
| プロジェクトパスは**翻訳済みかつ絶対パス**です (`wslpath -w`) | Windowsプロセスが `/mnt/c/…` を開くことができません。また、作業ディレクトリの権限がありません。 |
| `--singleton`は、**`tasklist`/`taskkill`の画像名による**検索を使用します | `pgrep`および`kill`は、Windowsプロセスを検知またはシグナルを送ることができません。これらのツールは`$PATH`ではなく`wslpath -u C:\Windows\System32`からアクセスしてください。なお、`appendWindowsPath`は設定可能ですが、存在しない場合が多くあります。 |

`kwik doctor` は検出結果を報告し、`kwik version` はそのホスト行にその旨を表示します。

```text
$ kwik doctor
 ok Solar2D Simulator: /mnt/c/Program Files (x86)/Corona Labs/Corona/Corona Simulator.exe (default)

$ kwik version
kwik 0.1.0
    lua: Lua 5.1
    host: linux/amd64 (WSL — the Simulator is the Windows one)
```

実行すると、Simulator に Windows が期待する通りのデータが渡されます。

```text
$ kwik run MyBook
    path handed to the Simulator: C:\Users\<username>\Documents\Kwik\MyBook\Solar2D\main.lua
==> launching /mnt/c/Program Files (x86)/Corona Labs/Corona/Corona Simulator.exe
    simulator from: default
 ok simulator started (pid 4242)
```

また、シミュレーター自体のログによって、その裏側からも `Loading project from: C:\Users\<username>\Documents\Kwik\MyBook\Solar2D` であることが確認されています。

ディストリビューションのファイルシステム上のプロジェクトでも動作するため（パスは `\\wsl.localhost\…` として渡されます）、初回試行はスムーズに行えます。ただし、上記の理由により、次点の設定となります。

2つのフラグは依然としてmacOSのみを対象としており、エラーを隠蔽するのではなく、その旨を明示しています。具体的には、`--refresh`（リソース変更時の再起動はmacOSのユーザーデフォルト設定です）と、`--editor`におけるシミュレーターの**ウィンドウアクティベーション**（`powershell.exe`を通じてベストエフォートで実行されますが、`--no-activate`ではスキップされます）です。

## 関連事項

- [プロジェクトの実行]({{% relref "/kwik_CLI/run" %}}) — 起動コマンド、ログモード、`--editor`
- [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}}) — エラーコードとプラットフォームのマトリックス
- [システム要件]({{% relref "/introduction/system_requirements" %}}) — Photoshop, Solar2D, VS Code

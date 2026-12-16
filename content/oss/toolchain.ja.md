---
title: "ツールチェーンの Kwik setup では、以下の項目について設定を行います。"
weight: 17
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 0fc529c470ba4b74
translated_at: "2026-12-16"
---

`kwik setup` は、よく「バックエンドをインストールする」と解釈されがちですが、実際には異なります。ここで説明するのは、ブックのビルドには不要なものの、3つのコマンドが利用しようとする**4つの外部ツール**についてです。このページでは、その詳細について解説します。具体的に何を調査するのか、それぞれの回答によって何が起こるのか、そして ComfyUI がどのように関わるのか（実際には関わりませんが、その理由については後半の2つのセクションで説明します）について詳しく述べています。

契約は `SPEC.md` §30 および `media-requirements.md` REX.3 であり、実装は `lua/lib/toolchain.lua`（調査および計画）と `lua/commands/setup.lua`（質問事項）です。

## 4つのツール

これらはどれも必須条件ではありません。それぞれが特定のコマンドへのアクセスを制御しており、`skip` は常に完全な回答となります。

| ツール | ゲートとは何ですか？ | 調査 | それを使用せずに |
|---|---|---|---|
| **ffmpeg** | `kwik record`、`ogv` 出力 | `which ffmpeg`、`ffmpeg -version`、**`theora`向けの`ffmpeg -encoders`** | `record` はフレームを保持したまま終了コード 3 で終了します。`ogv` は拒否されます。 |
| **ffprobe** | `kwik asset` HTMLレポート内の再生時間 | `which ffprobe`, `ffprobe -version` | レポートには警告が表示されますが、再生時間は含まれません。 |
| **python3** + `psd-tools pillow pyyaml numpy` | `kwik psd new`, `kwik icon` | `~/.kwik/venv/bin/python3` が**推奨**されます。それ以外の場合は `PATH` 上で `python3`/`python` を使用してください。`<interp> --version`。1パッケージにつき `-c "import <module>"` が1つ含まれます。 | どちらも pip で実行可能です。 |
| **iconutil** (macOSのみ) | `kwik icon` の `.icns` ファイル部分 | `which iconutil` | アイコンセットは保持され、`.icns` はスキップされます |

`ffprobe` には `ffmpeg` が同梱されているため、一度のインストールですべての行がカバーされます。セットアップ時にそのインストールに関する確認が**一度だけ**行われ、もう一方のツール `covered` について報告されます。

## プローブの実際のチェック内容

プローブは `{id, status, reason, path, version, source, theora, missing_packages, gates}` で、`status` ∈ `ok` / `missing` / `wrong` です。`wrong` は「on PATH」が「usable」ではないため、興味深い点です。

- ffmpegにはバイナリだけでなく、エンコーダーも含まれている必要があります。標準のHomebrew `ffmpeg`ではlibtheoraの提供が停止されたため、`ogv`は利用できなくなりましたが、`ffmpeg -version`では問題なく動作します。そのため、プローブは`ffmpeg -encoders`を実行して`reason = "no-theora"`を報告しますが、提示されるインストール内容は`ffmpeg`ではなく`ffmpeg-full`となります。
- **python3 は使用されたインタプリタを報告します。** `~/.kwik/venv` の venv は `PATH` よりも優先され、`source = "venv" | "path"` は `kwik doctor --json` へと引き継がれます。これにより、推測するのではなく、2台のマシンを正確に比較できるようになります。4つのパッケージのいずれかをインポートできないインタプリタを使用しているマシンの場合、不足しているパッケージ名とともに `wrong` / `no-packages` と表示されます。
- **`no-run`** は、バイナリが PATH に存在しているものの実行されなかったことを意味します。原因としては、シンボリックリンクの破損、クアランティン（隔離）フラグの設定、あるいは終了してしまうラッパーなどが考えられます。

## 3つの答えと、そこに存在しない1つの答え

セットアップでは、正常に完了した項目を表示した後、インストールされていない項目ごとに1つずつ質問を行います。

```
  ffmpeg is installed but has no theora encoder, so `ogv` output is unavailable.

  ▸ 1  install it now    brew install ffmpeg-full          (no sudo)
    2  print the command, I'll run it
    3  skip — record and ogv stay unavailable; everything else works
```

**「今すぐインストール」は、インストールに権限が不要な場合にのみ表示されます。** プランは `kind = "exec"`（brew、`winget`、venv）か、`kind = "print"`（`apt`/`dnf`/`pacman`、またはインストール可能なものが一切ない状態）のいずれかです。また、プリントプランのメニューには `1` が一切含まれていないため、`kwik` を実行してルート権限が必要なコマンドを実行させることはできません。

```
  ffmpeg is not installed, and installing it here needs root.
  Run this, then `kwik doctor` will see it:

      sudo apt install ffmpeg
```

このテキストは `toolchain.block()` によって生成され、`test/go/toolchain_test.go` にバイト単位で固定されています。貼り付けたブロックが、そのままテスト対象のブロックとなります。

各プラットフォームのプランの詳細は以下の通りです：

| ツール | darwin | Windows | Linux |
|---|---|---|---|
| ffmpeg / ffprobe | `brew install ffmpeg-full` (brew がある場合は実行、ない場合は表示) | `winget install Gyan.FFmpeg` — Gyanのビルドにはlibtheoraが含まれています（wingetを使用している場合は実行、そうでない場合は表示） | `sudo apt install ffmpeg` / `sudo dnf install ffmpeg` / `sudo pacman -S ffmpeg` — **プリントのみ**：PATHが通っているマネージャーを使用します |
| python3 | インタープリタがない場合は `xcode-select --install` (print) を、それ以外の場合は venv を使用します | `winget install Python.Python.3.12` 指定がない場合は none、それ以外は venv を使用します | `sudo apt install python3 python3-venv` 指定がない場合は none、それ以外は venv を使用します |
| iconutil | `xcode-select --install` (print) | — | — |

Pythonは常に`~/.kwik/venv`（Windowsでは`Scripts/`）にインストールされるだけで、システム側のインタープリタにはインストールされません。そのため、インストールを承諾してもディストリビューションのPythonを壊すことはありません。また、`kwik doctor`は後からであってもvenvの使用を推奨しています。

## CIや制限された環境向けの、非対話型モード

| フラグまたは変数 | 機能について |
|---|---|
| `--tools=ask` (デフォルト) | 調査を行い、不足しているツールについて一つずつ確認してください。 |
| `--tools=install` | 実行される可能性のあるすべてのオファーを受け入れます。プリント専用プランは、実行されるのではなくプリントのみが行われます（その場合、終了ステータスは **1** となります）。 |
| `--tools=print`, `--print-install` | すべてのブロックを表示し、何も実行せずに終了（exit 0）します。`--print-install` を異なる `--tools` の値と組み合わせることは、使用上のエラー（**1**）であり、サイレントな優先順位の変更ではありません。 |
| `--tools=skip` | インストールは不要です。各ツールは、ドキュメントに記載されている通りの劣化状態を維持します。 |
| `KWIK_NO_DOWNLOADS=1` | これは `skip` を意味します。フラグの内容に関わらず、(`--tools=install` は警告付きでダウングレードされます) |
| `--json` | 標準出力に1つのドキュメントとして出力されるため、人間が読みやすい形式で解析の手間を省けます。 |

終了コード：**0** は完了（「すべてスキップされました」の場合を含む）、**1** は使用方法エラー、またはすべてのインストールにルート権限が必要なマシンでの `--tools=install`、**8** はインストールステップの失敗（失敗したステップとその出力が表示され、ツールは未インストール状態となります）。

`--json` は `{mode, platform, venv, present[], tools[], installed, printed, skipped, failed, covered, exit}` を返します。`present` には質問が不要だった ID が格納され、各 `tools[]` レコードは `{id, status, reason, action, command, kind, path, version, block?}` です。`block` が印刷されたテキストであるため、`--json` は stdout をドキュメントのみに保持します。

## これらすべてを `kwik doctor` がどのように処理するか

何もインストールされていません。`doctor`は、各コマンドの横に4つのプローブを読み取り専用で表示します。ツールが見つからない場合は**警告**として表示され、エラーにはなりません。`ok = false`と終了コードは、ビルドを実際に中断させる要素（git、Simulator、プロジェクト、リリース）のために予約されています。`doctor --json`は、それらを2回保持します。一つは`checks[]`の通常の形式、もう一つは上記の正確なプローブ記録としての`tools[]`です。

## ComfyUI がこのリストに含まれていません

ComfyUIはツールチェーンのツールではなく、スキャン対象でもなく、カタログにも登録されていません。これは**バックエンド**に属しており、そのバックエンドはGuaardvarkが管理しています。Guaardvarkはレンダリングが必要な際にプラグインとしてComfyUIを起動し、その `models/` ディレクトリを所有し、どのワークフローを実行すべきかを唯一把握している存在です。KwikはHTTP経由でGuaardvarkと通信するため、Kwik自身がComfyUIを起動することはありません。

既存の ComfyUI が競合ではなくサポート対象となる理由は、そこに「採用するのではなく、利用する」というルールがあるからです。つまり、複製を作ったり、モデルを移行したり、自身の環境にカスタムノードをインストールしたり、意図しない再起動を行ったりする必要はありません。

## 指定されているが、ビルドは行われないもの

`setup`のバックエンド部分は設計段階にあり、まだ実装されていません（`SPEC.md` §30.4、`media-requirements.md` REX.3–REX.6）。現時点ではフラグが存在しないため、将来どのような仕様になるのかを知っておく価値があります。

| 計画済み | その動作について |
|---|---|
| `kwik setup --native` | venv、特定のコミットに固定された Guaardvark（`cloud-plus` フォーク）、そして `127.0.0.1` に紐付けられた Guaardvark 専用プラグインとしての ComfyUI |
| `kwik setup --docker` | ピン留めされたコミットにおけるフォーク独自の `docker-compose.yml` + `docker-compose.gpu.yml`。私たちのスタックがそこから乖離することはありません。 |
| ウェイトメニュー | 質問が1つあります。ダウンロードが始まる前にモデルのサイズが表示される仕様でしょうか？また、ウェイトはキャッシュ（`KWIK_MODEL_DIR`、`HF_HOME`、ComfyUIの`models/`）に保存されますか？ |
| `--cloud-only` | ローカルモデルは使用しません。生成はクラウドで行われ、クレジットを消費します。 |
| `--remove` | バックエンドを再度取り出してください |

**本日は `kwik setup` は `--tools` と `--print-install` のみを受け付けます。** `--native` は拒否されるのではなく無視されます。セットアップは、そのフラグが存在しないものとして上記の4つのツールを実行します。これこそが、[Guaardvark page]({{% relref "/oss/guaardvark" %}}) に Guaardvark 専用のインストール手順が記載されている理由です。

ツールが不足している場合とは異なり、ロックダウンされた環境において唯一失敗の原因となるのが、*モデルのウェイト*の欠落です。レンダリングジョブがエラーを出さずに何も生成しない状態は、エラーを出して停止する状態よりも深刻です。この非対称性は意図的なものであり、このページとバックエンドとの違いでもあります。

---
title: "Kwikのインストール"
chapter: true
weight: 1
translation: machine
translated_model: gemma4:26b-mlx
source_hash: dafbfb34603abe28
translated_at: "2026-12-16"
---

`kwik` バイナリを入手する3つの方法。リリース済みのバイナリであれば、Goのツールチェーンは不要です。

## リリース済みバイナリ

```bash
curl -fsSL https://raw.githubusercontent.com/Kwik-Dev/kwik5-CLI/main/install.sh | sh
```

`install.sh`はホスト（`uname`）を検出し、GitHub Releasesから`kwik_<version>_<os>_<arch>.tar.gz`をダウンロードします。環境変数を使用して、バージョンを固定するかディレクトリを選択してください：

```bash
KWIK_VERSION=0.1.0 KWIK_INSTALL_DIR=$HOME/.local/bin sh install.sh
```

Windowsをご利用の場合は、まず[Windows (WSL)]({{% relref "/kwik_CLI/windows_wsl" %}})を読み、**WSL内**でこれを実行してください。これによりLinux版がインストールされますが、動作させるためのシミュレーターはWindows版のものを使用します。

## `go install`

```bash
go install github.com/Kwik-Dev/kwik5-CLI/cmd/kwik@latest
```

## チェックアウト画面より

```bash
cd kwik5-CLI
go build -o kwik ./cmd/kwik

K=$PWD/kwik    # shorthand used throughout these pages
```

## リリースとCI

リリースは **GoReleaser** によって `v*` タグ (`.github/workflows/release.yml`) 上でビルドされます。これにより、macOS (amd64 / arm64) および Linux 用の `kwik_<version>_<os>_<arch>.tar.gz` と、さらに `checksums.txt` が生成されます。バイナリは単一の静的ビルド（CGO オフ）です。

CI (`.github/workflows/ci.yml`) は、プッシュおよびプルリクエストのたびに `go build`、`go vet`、`go test ./...`、`./kwik test` を実行します。

> **Homebrew tap** がまだ設定されていません。これには個別のリポジトリが必要です。`.goreleaser.yaml` に `brews:` ブロックを記述する場所があります。

## 次へ

- [インストールとセットアップ]({{% relref "/introduction/kwik_CLI" %}}) — `version`と`doctor`を使用してインストールを確認してください
- [プロジェクトの作成]({{% relref "/kwik_CLI/new" %}}) — まず最初に実行する手順
- [Utilities]({{% relref "/kwik_CLI/utilities" %}}) — プロジェクトに*plugin*をインストールするための`kwik install`

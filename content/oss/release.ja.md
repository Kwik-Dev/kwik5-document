---
title: "リリースを作成する"
weight: 30
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 6fed043b99c7f7c2
translated_at: "2026-12-16"
---


4つのチャンネルがあり、それぞれ独立したバージョンが存在します。各バージョンは、ビルドを行ったリポジトリによって公開され、そのタグの形式によって内容が判別できるようになっています。

| チャンネル | タグ | タグ付けしたユーザー | アーティファクト | アーティファクトが宣言するバージョン |
|---|---|---|---|---|
| CLI | `v0.1.0` | コミットした開発者 | `kwik_<ver>_<os>_<arch>.tar.gz` | `kwik version` (Go ビルド情報) |
| プラグイン | `YYYYMMDD-HHMM` | コミットした開発者 | `kwik5-plugin.tgz` | tarball 内の `version.txt` |
| エクスポート機能 | `v0.1.0` | コミットした開発者 | `*.ccx` + `version.txt` | アセットの横に `plugin/manifest.json` と `version.txt` が表示されます |
| テンプレート | `YYYYMMDD-HHMM` | `main` へのプッシュのたびに実行されるワークフロー自体 | `version.txt` + ソースアーカイブ | `version.txt` |

テンプレートタグのみが対象です。他の3つは人間がタグを付けます。そのタグが、そのツリーをリリースとして確定させる瞬間となるからです。

他の8つの公開リポジトリには、`kwik install` が解決できるアーティファクトは公開されていません。デプロイレーンでは、サイトとこのマニュアルを **commit** によってピン留めしています。具体的には `Kwik-Dev/kwik5-siteground` 内の `deploy/guides.lock` と `deploy/reference.lock` です。

タグは以下の4つのグループに分類されます：

| リポジトリ | タグ |
|---|---|
| `kwik5-plugin_build`, `kwik5-sample-books`, `kwik5-document`, `kwik5-guides` | 以下のステージタグ `kwik5-sample-books` には、かつて `base-proj` プロデューサーだった際の `2025…` タグが10個含まれています。なお、そのバケットは廃止されています。 |
| `plugin_movie` | `v0.1`、および履歴として保持されている2つの `archive/…` タグがあります。`build.yml` は任意の `v*` タグに対して `plugin.movie-<version>.zip` を公開しますが、`v0.1` はそのワークフローよりも前のものであるため、リポジトリにはまだリリースがありません。 |
| `kwikTheCat`, `biscuit-comes-home` | 翻訳対象のテキストを入力してください。 |
| `Solar2D-Graphics-Extensions` | なし — ブランチ（`dev_apple`, `master`）のみが参照されています |

## 順序とその理由

1. **`kwik5-plugin`** — `git tag 20261127-1200 && git push origin 20261127-1200`. このワークフローは、tarballのビルド、タグの宣言の検証、公開、そしてバージョンフィードへの通知を順に行います。
2. **`kwik5-exporter`** — `git tag v0.1.0 && git push origin v0.1.0`。このワークフローは、`template_ref`（デフォルトは`develop`）で`kwik5-project-template`をチェックアウトし、それをもとに`base-proj`を構築します。そのため、パネルのリリースには、スキャフォールディングの元となったテンプレートツリーが記録されます。
3. **`kwik5-CLI`** — `git tag v0.1.0 && git push origin v0.1.0`. GoReleaser はまず Go のテストを実行し、未コミットの変更（dirty tag）がある場合は処理を中断します。
4. **`kwik5-project-template`** — タグ付けは不要です。`main` へのプッシュがリリースとなります。スケルトンの変更に対して個別のスナップショットが必要な場合は、ワークフローを実行してください。

`kwik install`はダウンロードしたtarballから`requires.cli`を読み込み、互換性のないプラグインを中途半端にインストールするのではなく、exit 3でエラーを返します。そのため、CLIの最低限の動作要件は、理想ではなく、あくまで実態に基づいた正直なものである必要があります。

## リリースを修復する

タグにすでにリリースが存在する場合、すべてのワークフローは `gh release upload --clobber` で公開されます。リリースが存在しない場合にのみ `gh release create` が実行されます。これにより、リリースを再実行することが可能になります。アセットが不足している場合や、誤ったタグにアタッチされた場合は、`workflow_dispatch` を使用してタグ名を指定した上で、ワークフローを再度実行してください。タグを移動させると、そのタグをピン留めしているすべてのプロジェクトが壊れてしまうため、タグの付け直しは行われません。

エクスポートの実行には、2つの入力が必要です。1つ目は必須となる `tag`（既存である必要があります）で、2つ目はオプションの `template_ref` です。これは、`develop` 以外のテンプレートブランチに対してパネルを構築する場合と同じ仕組みです。

## stageタグ

リリースセット内の各リポジトリには、**pre-release**として公開される「`YYYYMMDD-stage` — `20261128-stage`」という名前のタグが付与されています。このフラグが重要な仕組みとなっています。`kwik install`および`kwik update`は、「最新」を解決する際にpre-releaseをスキップするため、ステージタグが安定版（stable）チャネルと誤認されることはありません。一方で、ステージレーンでは**タグによって**ピン留めすることが可能であり、これはオペレーターによる明示的な選択となります。リリースの本文には、ステージセット（各リポジトリにつき1つのコミットと、それが提供するアーティファクト）が記載されます。

ステージタグはレーンを固定するためのものであり、それ自体が何かを出荷するわけではありません。そのため、`kwik5-document`、`kwik5-guides`、`kwik5-sample-books`、および`kwik5-plugin_build`には、アセットが一切含まれていないステージタグが付与されています。

## バージョンフィード

`kwik5-CLI/versions.json` を使用すれば、4回のAPIコールを行うことなく、最新の情報を一箇所で確認できます。

```json
{
  "cli": "v0.1.0",
  "template": "20260518-1743",
  "plugin": null,
  "exporter": null,
  "min_cli": "0.1.0",
  "updated": "2026-11-27T05:18:59Z"
}
```

これは**ピンのソースではなく、フィードです**。プロジェクトがインストールするものは、依然として各リポジトリ独自のリリースから取得され、ピンはプロジェクトの `.kwik/project.json` に保存されます。更新方法には2通りあります。一つは、生成ワークフロー（`{channel, tag, protocol?}`）からの `repository_dispatch`、もう一つは、ジョブのトークンが読み取り可能なチャンネルを照会する毎日のリフレッシュです。したがって、生成リポジトリには `kwik5-CLI` への書き込み権限を持つ `VERSIONS_TOKEN` シークレットが必要です。これがない場合、フィードはスケジュールされたリフレッシュまで遅延しますが、リリース自体は正常に完了します。

`null` チャンネルは「不明」であることを意味しており、「存在しない」という意味ではありません。その場合、CLIは該当のリポジトリに直接問い合わせを行います。

## タグを付ける前に

- `kwik5-CLI`における`make check` — `go test ./...`ではありません。Makefileの4番目のターゲットがスペックを実行しますが、そこに組み込みスクリプトセットの解説が含まれています。
- `./copy_photoshop.sh && ./copy_solar2d.sh`をクリーンにした直後の`kwik5-exporter`における`bun run build && bun run test:exporter`です。`base-proj`なしでビルドされたバンドルは、インストールはされますが、最初の`kwik new`で失敗します。
- このリポジトリの `hugo` と `python3 scripts/check-docs.py` について：マニュアルは `deploy/reference.lock` のコミットから公開されているため、そうしないとテーブルの破損が検知されずにリリースされてしまいます。
- サイトの`cd guides && hugo`について：deploy laneは`deploy/guides.lock`のピンからビルドを行うため、そのピンを更新する作業自体が、レビュー対象となる個別のコミットとなります。

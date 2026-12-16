---
title: "オープンソースのリポジトリ"
chapter: true
weight: 7
translation: machine
translated_model: gemma4:26b-mlx
source_hash: f412de9baaf839cd
translated_at: "2026-12-16"
---

Kwik 5は [`Kwik-Dev`](https://github.com/Kwik-Dev) にある14個のリポジトリで構成されており、すべてMITライセンスの公開リポジトリです。そのうち13個はここに記載されています。14個目の `guaardvark` は他者のプロジェクトのフォークであり、名前が登場する際はすべてそのプロジェクトのクレジットとして記載されています。お客様が実行するすべての機能はこれらのリポジトリに含まれています。有料製品であるGPUの実行時間およびクレジット管理機能は **Kwik Cloud** であり、これはリポジトリには含まれません。ここにある機能を利用するのにアカウントや `kwiksher.com` は必要ありません。詳細は [Running it all locally]({{% relref "/oss/local" %}}) をご覧ください。

13個すべてが同じ種類のレポジトリというわけではありません。その違いによって、変更を加えた際に何が影響を受けるかが決まります。

|  | リポジトリ |
|---|---|
| **リリースチャネル** — CLIによってインストールされるアーティファクトを公開します | `kwik5-CLI`, `kwik5-plugin`, `kwik5-exporter`, `kwik5-project-template` |
| **ビルドツール** — 特定のコミットで利用され、公開は行いません | `kwik5-plugin_build` |
| **サンプルブック** — コンテンツと、それを制作するパイプライン | `kwik5-sample-books`, `kwik5-sample-bookstore`, `kwikTheCat`, `biscuit-comes-home` |
| **ネイティブ Solar2D プラグイン** — Kwik コンポーネントではなく、サードパーティ製の拡張機能です | `Solar2D-Graphics-Extensions`, `plugin_movie` |
| **フォーク** — アップストリームのプロジェクトをベースにした、私たちのブランチ | `guaardvark` |
| **サイト** — デプロイ専用のレーンによって構築されており、それ自体でコンテンツを公開することはありません | `kwik5-document`, `kwik5-guides` |

## 14の

| リポジトリ | 所有しているもの | 公開します | タグ |
|---|---|---|---|
| `kwik5-CLI` | `kwik` コマンド：ホストへ移動し、すべてのサブコマンドに対応する Lua を実行します | `kwik_<version>_<os>_<arch>.tar.gz` | `v0.1.0` |
| `kwik5-plugin` | Solar2Dのランタイムおよびエディタ（`kwik.lua`, `kwik/`, `resources/template`） | `kwik5-plugin.tgz` | `YYYYMMDD-HHMM` |
| `kwik5-plugin_build` | パッカー：`build.sh`、コミット済み：`luac`、アーカイブのレイアウト | なし | — |
| `kwik5-exporter` | Photoshop UXPパネル (`src/`, `plugin/manifest.json`) | `com.kwiksher.kwik5.exporter_PS.ccx` + `version.txt` | `v0.1.0` |
| `kwik5-project-template` | プロジェクトのスケルトン `kwik new` クローン | `version.txt` + GitHub のソースアーカイブ | `YYYYMMDD-HHMM` |
| `kwik5-sample-books` | リファレンスサンプルブック：`Photoshop/book`、`Solar2D/App/book`、およびそれらに関連するスクリプト | なし | — |
| `kwik5-sample-bookstore` | ストアのサンプル：`Photoshop/bookTOC`、`App/bookTOC`/`bookFree`/`bookOne`、`BookServer/`、およびそれらを提供するゲート付きショップ — `cloudflare/`（プライベートなR2バケット上で動作するWorker）と、ストアのトランザクションを検証し、Workerがチェックするトークンをミントするサービスである`cloudflare/entitlement/` | nothing: Workerとサービスは手動でデプロイされるため、`kwik install`によって解決されるものではありません。 | — |
| `kwikTheCat` | 出版済みの12ページの絵本 — Photoshopブック + `Solar2D/App/kwikTheCat`、`dev`/`prod` バリエーションの `main.lua`、`config.lua`、`build.settings` を含む | なし | — |
| `biscuit-comes-home` | テキストから生成されたブック：1つのFountain形式の脚本がPSDとLuaを制御し、`Scripts/build_book.sh`とそのゲートを動かします | なし | — |
| `Solar2D-Graphics-Extensions` | `plugin.gfxe`: Solar2D 用の SVG 1.1/2.0、アニメーション WEBP、QOI、PNG、JPEG デコーダー | なし | — |
| `plugin_movie` | `plugin.movie`: 同期されたオーディオを含む、`CoronaExternalTexture`にレンダリングされたOgg Theoraビデオ — `ANSH3LL/plugin_movie`のフォーク版。さらに、4つのプラットフォーム向けにビルドを行うCIも含まれています。 | `v*`タグ上の`plugin.movie-<version>.zip` | `v0.1` |
| `guaardvark` | ローカルの生成スタック（ComfyUI、LLM、オーディオ、アップスケーリングなどのアップストリームのAIワークステーション）に加え、`kwik script run render_*`が通信を行うフォークの`cloud-plus`ブランチが含まれます。 | nothing: `install.sh` がブランチから取得されました。タグはアップストリームのものです。 | `v3.3.0` (アップストリームの) |
| `kwik5-document` | このマニュアル (Hugo, Relearn) | なし | — |
| `kwik5-guides` | ランディングページと、the `/guides` マニュアル（Hugo、テーマなし） | なし | — |

この章では、*Advanced* でではなく、こちらで書店サンプルについて詳しく解説します。店舗のモデルとアセット、サーバー、有料書籍のゲート、そしてストアによる購入確認について説明します — [Bookstore]({{% relref "/oss/bookstore" %}})。

**一行目は私たちのプロジェクトではありません。** `guaardvark` は Albenze, Inc. による MIT ライセンスの AI ワークステーション（[upstream](https://github.com/guaardvark/guaardvark)）です。私たちのプロジェクトは `cloud-plus` ブランチであり、クラウドチャットプロバイダーの削除、Runpod LoRA トレーナー、Film Crew のアップグレードなどが含まれ、その管理責任も負っています。フォーク元のすべてのクレジットは upstream に帰属しますが、本章ではプロジェクトを Kwik リポジトリのリストに吸収するのではなく、その事実を明記しています。これがここに記載されているのは、Kwik のコンポーネントだからではなく、お客様が実行する環境の一部だからです。どのリリースチャネルでも解決できないため、`install.sh` はタグからではなく、このブランチから取得されます。

ドキュメントもここにはコピーされていません。ドキュメントはリポジトリ内で常に最新の状態に保たれています。そのため、本章の最後にあるページは、リポジトリが所有していないプロジェクトの「第2のマニュアル」ではなく、参照先とフォークによる差分のみを示すものとなっています。

## リリースチャネルごとに1つのプロデューサー

3つの他のリポジトリのアーティファクトを含む単一のリリースに代わる新しいレイアウトです。リポジトリは自身でビルドしたもののみを公開し、CLIは各チャンネルをその作成元のリポジトリから取得します。

| チャンネル | リリース元 | アセット | 読者がそれを使ってできること |
|---|---|---|---|
| CLI | `kwik5-CLI` | `kwik_<version>_<os>_<arch>.tar.gz` | `install.sh`を解凍して`KWIK_INSTALL_DIR`に展開します |
| プラグイン | `kwik5-plugin` | `kwik5-plugin.tgz` | `kwik install`を解凍して`Solar2D/lua_modules/`に展開します |
| エクスポート機能 | `kwik5-exporter` | `com.kwiksher.kwik5.exporter_PS.ccx` | ダブルクリックしてください。Photoshopがインストールします。 |
| テンプレート | `kwik5-project-template` | ソースアーカイブ + `version.txt` | `kwik new` はブランチをクローンし、ピン留めされたビルドはタグを読み取ります |

展開されるすべてのアーティファクトには `version.txt` (`version=`, `requires.cli=`) または `plugin/manifest.json` バージョンが含まれているため、CLI はタグ名から推測するのではなく、ダウンロードした内容を直接確認できます。それ以外にチャンネルはありません。ブック、2つのネイティブプラグイン、パッカー、および2つのサイトは、`kwik install` が解決するアーティファクトを公開していません。`plugin_movie` の `plugin.movie-<version>.zip` は Solar2D プラグインのバンドルであり、`kwik` ではなく Solar2D の標準的な方法でインストールされます。また、`kwik5-sample-books` の10個の日付タグは、ライブチャンネルではなく、廃止された `base-proj` バケットです。

## ステージタグ

リリースセット内のすべてのリポジトリには、意図的に**pre-release**として公開された `20261128-stage` タグが付与されています。これは、`kwik install` および `kwik update` が「最新」を解決する際にpre-releaseをスキップするためです。これにより、ステージタグが安定版（stable）チャネルと誤認されることはありません。一方で、ステージレーンはタグによって固定されるため、オペレーターによる明示的な選択となります。

## ブランチ

12個のうち11個は**`main`**をデフォルトとしています。これは、読者が最初にアクセスするブランチであり、リリース時のタグ付けに使用されるブランチです。`Solar2D-Graphics-Extensions`は、長年使用されている`dev_apple`（その隣には`master`があります）を維持しており、ここがこれまで拡張機能の動作コードが常に格納されてきた場所です。

`guaardvark` は、デフォルトが `main` ではない唯一のリポジトリです。その理由は、このフォークにあります。`main` はアップストリームの fast-forward 専用ミラーであるため、デフォルトは私たちのすべての内容が含まれているブランチである `cloud-plus` に設定されています。

`develop`は統合ラインであり、リファレンスがデプロイまたは解決される場所、すなわち4つのチャンネルリポジトリである`kwik5-sample-books`、`kwik5-document`、`kwik5-guides`に存在します。`kwik5-plugin_build`、`kwikTheCat`、`biscuit-comes-home`、`Solar2D-Graphics-Extensions`には存在**しません**。そこに統合ラインを作成することは、読者の利益にならない、同期させるべき2つ目のブランチを生み出すことを意味します。

## ガバナンス、および各リポジトリの具体的な内容

同時に公開された8つの要素 — 5つのチャンネル/ツール用リポジトリ、`kwik5-sample-books`、本マニュアル、そしてこのサイト — は、すべて共通のセットを備えています：

- `LICENSE` (MIT, **kwiksher**が権利を保有し、各年ごとに管理), `README.md`, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.github/ISSUE_TEMPLATE/`, `PULL_REQUEST_TEMPLATE.md`;
- シークレットスキャニングとプッシュ保護、Dependabotによるアラートと自動セキュリティ修正
- タグが `kwik install` にとっての信頼の基準であるため、`refs/heads/main`、`refs/heads/develop`、`refs/tags/*` に加えて `deletion` と `non_fast_forward` の2つのルールセットが存在します。また、一部には `protect main` や `protect shared branches` が含まれているものもあります。

リリースセットに含まれない2つのネイティブプラグインと2つのブックリポジトリ — `plugin_movie`, `Solar2D-Graphics-Extensions`, `kwikTheCat`, `biscuit-comes-home` — は、`LICENSE` と `README.md` のみを保持しています。`plugin_movie` には `protect main` ルールセットが追加されています（保護する価値のあるリリースワークフローが存在します）。他の3つには含まれていません。これらはどれもチャンネルではないため、ダウンストリームからの信頼は得られていません。

フォークはそれとは別の管理下にあります。ライセンス、セキュリティポリシー、および行動規範はアップストリームのものが適用されるため、上述のタグやルールセットの仕組みについて、こちらから言及することはできません。

## この章では

- [手動でのリポジトリ構築]({{% relref "/oss/build" %}}) — 各ツリーが必要とする要素を、依存関係の実行順に解説します。
- [すべてをローカルで実行]({{% relref "/oss/local" %}}) — アカウントも`kwiksher.com`も不要です。ローカルのエンドポイントに対してkwik-CLIを実行し、ローカルのGuaardvarkに対してブックパイプラインを実行します。
- [ツールチェーン `kwik setup` が問いかける内容]({{% relref "/oss/toolchain" %}}) — 4つの外部ツール、プローブが実際にチェックしている内容、そしてなぜ ComfyUI がその対象に含まれないのかについて。
- [CIワークフロー]({{% relref "/oss/ci" %}}) — Kwikアーティファクトをビルドするすべてのワークフロー、そのトリガー、ランナー、およびビルドを拒否する条件について。
- [リリースを作成する]({{% relref "/oss/release" %}}) — タグの形式、順序、およびバージョンフィードについて
- [Guaardvark]({{% relref "/oss/guaardvark" %}}) — 本章におけるフォークについて：作成者は誰か、`cloud-plus`は何を追加するのか、そしてなぜドキュメントが独自のレポジトリに保持されているのかについて解説します。

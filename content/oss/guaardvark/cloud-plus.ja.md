---
title: Forkの機能
weight: 36
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 48509cf563d1c012
translated_at: "2026-12-16"
---

`cloud-plus` がアップストリームに追加する機能

Guaardvarkのアップストリームは**ローカル専用**となりました。コミット `001d960c`（*"remove(chat): cloud chat providers and the master cloud switch"*、`4fe7406a`としてマージ済み）により、Mistralプロバイダー、プロバイダー選択API、`cloud_models_enabled`スイッチ、およびOpenAI互換ルートが削除されました。これについては、*"ホストされたモデルを利用するためのサポートされている方法は、Uncle ClaudeとMCPサーバーである"*という方針に基づいています。

`Kwik-Dev` フォークは**そのような立場はとっていません。** そのメインラインは、アップストリームにフォーク独自の作業を加えた `cloud-plus` です。ローカルの Ollama がデフォルトとして維持され、クラウドレイヤーはオプトイン形式で、二重のゲートによって保護されています。

| リファレンス | 役割 |
|---|---|
| `main` | `upstream/main`の完全なミラーであり、早送り再生のみ可能です。フォークによる作業は一切受け付けません。 |
| `cloud-plus` | フォークのメインライン — アップストリームとフォークによる作業の両方を含みます。CIはここで行われます。 |
| `keep-cloud-providers` | アップストリームによる削除を差し戻す単一のコミット — 正式な分岐の記録。 |

> いつでも完全なデルタ（`git log --no-merges --oneline upstream/main..cloud-plus` および `git diff --stat upstream/main cloud-plus`）を利用可能です。
>
> **ソース:** [CLOUD_PLUS_FEATURES.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/CLOUD_PLUS_FEATURES.md) · [docs/CLOUD_PLUS.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/CLOUD_PLUS.md)

## 1. クラウドLLMプロバイダーが再導入されました

このフォークにより、削除されたクラウドチャットスタックが復元されるとともに、マルチプロバイダーによるエスカレーション機能を備えたOpenAI互換のレイヤーが追加されます。

- 復元されたMistralプロバイダーに加え、**OpenAI互換のチャットプロバイダー**も利用可能です。
- **スマートなマルチプロバイダー・エスカレーション** — OpenAI互換のエンドポイントを主要なチャットエンジンとして使用し、プロバイダー間でフォールバックおよびエスカレーションを行います。OpenAI互換のLLMガード、およびCharacter Generator / コンセンサスルーティングは、マスタークラウドスイッチによって制御されます。
- **マスタークラウドスイッチも `get_default_llm` を制御します** — オフの場合、OpenAI互換のエンドポイントがアクティブな間は、ローカルのOllamaモデルはロードされません。
- **クラウドLLMのストリーミングにおけるUTF-8の強制適用** — ストリーミング返信時の文字化けを修正します。
- **`.env` オプションの変数がドキュメント化されました** — OpenAIのベースURLの指定が必須となります（デフォルトの `api.openai.com` は使用されません）。また、vision機能は `OLLAMA_BASE_URL` のみを使用します。
- **Music-prompt rewriterはクラウドの同意設定を尊重し**、ローカルでのフォールバックにも対応しています。

### クラウドレイヤーをオンにする

トークンがマシンから送信される前に、以下の3つの条件をすべて満たしている必要があります。

1. **プロバイダーが設定されています**（`.env` にキー/エンドポイントが存在します）。
2. **マスタースイッチがONになっています** — `cloud_models_enabled` (デフォルトは**off**)。
3. そのプロバイダーがアクティブなチャットプロバイダーとして**選択されています**。

エンドポイントを設定しただけでは、同意したことにはなりません。スイッチをオフにすると、選択されている設定に関わらず、チャットは即座にローカルのOllamaに戻ります。

```ini
# Mistral
MISTRAL_API_KEY=...
GUAARDVARK_MISTRAL_MODEL=mistral-large-latest   # optional

# Any OpenAI-compatible endpoint: OpenAI, OpenRouter, Groq, Together, vLLM, ...
GUAARDVARK_OPENAI_BASE_URL=https://openrouter.ai/api/v1   # required — no implicit default
GUAARDVARK_OPENAI_API_KEY=...                             # optional for local endpoints
GUAARDVARK_OPENAI_MODEL=gpt-4o-mini                       # optional
```

他のツールでグローバルにエクスポートされた生の `OPENAI_API_KEY` は、**決して**読み込まれません。`GUAARDVARK_` プレフィックスを付けることで、オプトイン（利用の選択）が可能になります。`.env` を編集した後は、バックエンドを再起動してください。

APIより：

```bash
B=${GUAARDVARK_URL:-http://localhost:5055}
curl -s $B/api/llm/provider                    # switch, provider, cloud_active, keys
curl -s -X POST $B/api/llm/cloud-enabled -H 'Content-Type: application/json' -d '{"enabled":true}'
curl -s -X POST $B/api/llm/provider      -H 'Content-Type: application/json' -d '{"provider":"openai"}'
curl -s -X POST $B/api/llm/provider/test       # live round-trip
```

`POST /api/llm/provider` マスタースイッチがオフの状態（`400`）ではクラウドプロバイダーを**拒否**します。また、選択したプロバイダーのキーが消えた場合、`get_active_provider()` は自動的に Ollama へ切り替わります。キーの紛失やスイッチのオフによって、チャットが利用不能なプロバイダーに固定されてしまうことはありません。

UI内の **Settings → Model Management** をご確認ください。「Enable Cloud Models」のトグルがマスタースイッチとなります。クラウドプロバイダーがチャットを提供している間は、「⚠ Cloud model active — chat is sent to …」というバナーが常時表示されます。

**クラウドに送信されないデータ:** チャットプロバイダーに関わらず、エンベディングとRAGは常にローカルのOllama内に保持されます。

## 2. ComfyUIとGPU (macOS / MPS) — アップストリームへの貢献

このフォークが開始された際、最も大きな新機能の追加は、Apple Silicon上でのComfyUIによる画像・動画生成でした。これは、バンドルされたディレクトリのチェックではなく、ライブ・サーブ・プローブを使用する仕組みです。**その大部分は、現在ではフォーク限定の機能ではなくなっています。** PR #182、#183、および #197 は `upstream/main` にマージされており、現在では MPS、Z-Image ComfyUI ルート、共有モデルホーム、`/object_info` プローブ、およびモデルごとの VRAM リザーブが備わっています。アップストリーム側も、これらに対して独自の `docs/HARDWARE.md` クレジット #182/#183 を付与しています。以下のリストは「フォークにのみ存在する機能」ではなく、「フォークが貢献した機能」としてご覧ください。

- **ComfyUIのMPS GPUサポート、自動起動、およびステータスチェック機能。** *Upstream.*
- バンドルされたディレクトリではなく、ライブな `/object_info` からエンジンを検出します。ヘルスプローブにより、`:8188` 上のプロセスが自社のものであることが証明されるようになりました。これにより、同じポートで動作している外部の ComfyUI が「実行中」と判定されることはありません。*Upstream.*
- **ComfyUIを使用したApple Silicon上でのZ-Image生成**。Z-Imageグラフ内でのみLoRAを適用したモデルを使用し、学習済みLoRAをComfyUIへ自動的にリンクします。*Upstream.*
- **`/imagemodel comfyui` チャット画像バックエンド**：ダウンロード状況に関わらず受け入れられます。*Upstream.*
- レジストリに**モデルごとのVRAM予約量**を定義（MiniMax H3 5.0 GB, Wan 2.2 14B 1.0 GB）できるようになりました。これにより、ComfyUIの動作が重い状態でも、レンダリングが中断されることがなくなります。*Upstream.*
- **Shared ComfyUI model home** を `GUAARDVARK_COMFYUI_DIR` (`~/ComfyUI-Shared`) と `extra_model_paths` ブリッジを介して提供。これにより、Guaardvark と Comfy Desktop は同じウェイトを共有します。*Upstream.*
- **ComfyUI idle model unload** — この機能は、現在唯一フォーク版でのみ提供されている機能です。レンダリング直後にユニファイドメモリ上に保持されていたウェイトを解放する仕組みがないため、アイドル状態のComfyUIは24 GBのZ-Imageをメモリ上に保持し続けてしまい、その結果、直前のジョブが残したメモリ不足によって次のジョブが拒否されてしまいます。このフォーク版では、ComfyUI自身のキューが空になったタイミングで、**アイドル状態**（レンダリングごとではなく、バッチ処理を妨げないようにするため）でアンロードを行います。設定は `POST /free` を通じて `GUAARDVARK_COMFYUI_MODEL_FREE_DELAY_S`（デフォルトは `120`、`0` で無効化）で行えます。これは、起動したプラグインではなくComfyUI自体にリクエストを送るため、同じポートを使用しているComfy Desktopでも動作します。

## 3. 映像制作チームによる制作

Film Crew パイプラインをベースに、Live-UI とワークフローのアップグレードを実現しました。

- **レンダリング中に進捗状況をリアルタイムで確認できます。**
- **レンダリングの再開機能 + ショットごとのクリップ保存** — レンダリングの一時停止と再開が可能です。完了したショットは即座に保存されるため、再試行時にスキップできます。
- **ストーリーボード生成の進捗インジケーター**：ストーリーボードの生成中に、対象のLoRAが更新され、不足しているものは削除されました。
- **`docs/film-crew-scripts`** からスクリプトテンプレートを読み込みました。Fountainから制作スタッフ向けの変換スキルとサンプルが含まれています。
- **Film Crew エージェントは OpenAI 互換のプロバイダーを経由してルーティングされ、クラウドの同意によって制御されます。**
- **設定可能なI2Vの速度/品質環境変数**、および**ミュージックビデオ承認パネル内のI2Vモデルドロップダウン**
- `ProductionDetail`と`CreateProductionDialog`で**折りたたみ可能なアラート**が利用可能になりました。
- Final `final.mp4` はブラウザ上で再生され、Production ページに表示されます。

## 4. ビデオエディターとFFmpeg

- カメラのみの動きによる、FFmpegの**still-to-video**生成
- FFmpegのKen Burns効果によるズーム/パンにおいて、フォーカスポイントを自由に設定できます。パンの方向にはランダム設定も含まれています。
- **フレーミングモード** — レターボックス / ズームしてフィット / 画像に合わせる
- **キャプションの書き出し/読み込み**に加え、コードエディタによるキャプションの編集機能も備えています。
- **ビデオエディターのBinパネルでドラッグによる並べ替えが可能に。** 上下矢印の並べ替えボタンもご利用いただけます。
- FFmpegによるバッチ処理の結果が、正しいカウントとともにビデオライブラリに表示されるようになりました。

## 5. Audio Foundry、音声、および音楽

- MPSへの対応に加え、リモート環境でも利用可能なAudio Foundryを搭載しています。
- **外部のwhisper.cppサーバーを経由したSTT**
- 音楽生成の進捗状況を表示する、**Cloud music-prompt rewriter**
- ドキュメントにオーディオガイド（セットアップ、モデル、MPS/CUDA、リモート、whisper）を追加しました。

## 6. キャスト / LoRA

- **キャラクター生成の実行ごとのショット数 (16/32)**：ショット数ごとにアングル分布が記録されます。
- ユーザーメッセージから解決されたLoRAを`generate_image`にキャストします。生成処理は独自のCeleryキューで実行されます。
- **ローカルでのフォールバック機能を備え、qwen3.8 vision plus とクラウドのコンセンサスモデルを介してルーティングされる ID 同期**
- 代替プラグインとしての **RunPod remote LoRA trainer** — SDKの依存関係、podランナー、S3/R2への入力ステージングおよび出力バケット+プレフィックス、インサービス・スモークモード (`plugins/runpod_lora_trainer/`) を搭載。

## 7. UI / モデル管理

- **モデル管理UIに加え、ステータスバーにはクラウド上のモデルが表示されます。**
- **折りたたみ可能なアラート** — モデル管理セクションやダイアログで使用される、クリックで開閉可能な共通のアラートコンポーネントです。
- **MUI `Collapse`/`Grow` ref の修正**および、修正済みのフロントエンドビルド。

## 8. このフォークが所有する CLI

アップストリームでは `guaardvark`（`cli/llx` パッケージ）が提供されています。このフォークは、アップストリームのツリーには存在しない独自のコマンド体系である `cli/llx/commands/_fork/`（30個のモジュール。そのほとんどがコマンドグループまたはその拡張機能）を追加しています。これらはアップストリームのコマンドを置き換えるものではありません。フォークのモジュールは、新しいグループ（`COMMAND_NAME` + `app`）を宣言するか、アップストリームの既存のグループ（`audio`, `film-crew`, `music-video`, `settings`）を拡張するかのいずれかを行います。

**上流の15グループには以下が含まれていません：**

```
api  approvals  cast  connections  content  guard  improve  infographic
llm  system-map  training  upscale  video-editor  websearch  wordpress
```

これにより、Studioとターミナルの間のギャップが解消されます。`cast`はCast LibraryとLoRAトレーニングを、`upscale`はアップスケーラーを、`infographic`と`video-editor`はそれぞれのプラグインを、`training`はデータセットを、`websearch`はリサーチを、`wordpress`はパブリッシングを、`llm`はクラウドプロバイダーとその同意スイッチを、そして`system-map` / `improve`はコードインテリジェンスのページを制御します。

**アップストリームのグループ内:**

- **ジェネレーターにおける`--dry-run`** — `images generate`、`videos generate|from-image|combine`、`audio music|sfx`、`generate image|csv`は、送信するリクエストをプリントし、何も送信しません。
- **`reproduce <id>`** — `images`、`videos`、`music-video`、`film-crew`、`audio`、および`infographic`は、メインデータベースに追加された生成記録から、記録されたレンダーが使用したリクエストと全く同じものを再構築します（フォークのissue #8を参照）。`--dry-run`には実行されるコマンドが表示され、`--yes`でそのコマンドを再実行できます。
- **`api request <METHOD> <PATH>`** — セキュリティを考慮したエスケープハッチとして機能し、名前付きコマンドが存在しない場所でも、すべてのバックエンドルートにアクセス可能です。すべての試行（許可、拒否、失敗、ドライラン）はローカルの監査ファイルに追記されます。`--dry-run` は、リクエストを送信することなく、判定結果とリクエスト内容を表示します。`api routes` は、実際に提供されている内容をリストアップします。

**整合性を保つための仕組み** — ご自身でフォークを管理されている場合は、この部分をコピーしておく価値があります：

- `cli/llx/commands/_fork/api_coverage.py`では、すべてのバックエンドAPI領域について、名前付きコマンドによって制御されているか、あるいは理由を明記した上で `NOT_EXPOSED` として宣言されている必要があります。アップストリームで新しい領域が追加された場合、`test_spec_parity.py` が失敗してその領域名を通知するため、CLI がバックエンドに対して静かに遅延してしまうことがありません。（3.9.0 のマージの際、この仕組みによって `image_to_3d`、`varkvid`、`update` およびその他8つの項目が表面化しました。）
- `cli/tests/golden/` 内のゴールデン `--json` スナップショットは、CI において `llx` のカバレッジの下限を設定しています。これにより、キーの名前変更や削除が発生した場合、後続のスクリプトではなく、ビルド自体が失敗するようになります。
- 3つのテストティア（`unit`、`contract`、`e2e`）があります。e2eティアでは、実際のFlaskアプリをスクラッチデータベースに対してプロセス内で起動します。これにより、ポート、サブプロセス、GPUを使用することなく、CLIとバックエンドが一致していることをスモークテストで証明できます。

## 9. Ops、MCP、およびローンチ

- `start`/`stop` スクリプト内での **オプションの MCP サーバーの起動とクリーンアップ**
- `.codex-ready/` プロジェクトタイプの一覧 (cli-python, frontend-react, gpu-plugins-ml, monorepo, python-api)
- **ポータブルなチェックアウト** — トラッキング対象のファイル内に絶対パスが含まれません。
- **Fork Branch Workflow** の図と、**生成システム**のブロック図。
- CIは、フォークした作業内容が含まれるブランチである`cloud-plus`上で実行されます。

## 10. セットアップ方法

```bash
git clone -b cloud-plus https://github.com/Kwik-Dev/guaardvark.git
cd guaardvark
./start.sh
```

`./start.sh`は`.env`を作成し、必要なものをインストールしてマイグレーションを実行した後、バックエンド、Redis、Postgres、およびプラグインセットを起動します。これは、アップデート後の初回起動時にコンパイルされた**Reactプロダクションビルド**（メモリ使用量 約3 GB）を提供します。ライブリロードを使用する場合は`./start.sh --dev-server`を使用するか、`.env`で`GUAARDVARK_FRONTEND_SERVE=dev`を設定してください。

### インストーラーは動作しますが、デフォルトではアップストリームにインストールされます。

`install.sh`はアップストリームの未修正の状態で、フォークを認識しません。バージョン3.9.0以降では、**最新の署名済みリリース・タグ**をインストールしてそのタグの署名を検証するようになり、`main`の先端をクローンすることはなくなりました。両方のオーバーライドを使用して、フォークのパスを指定してください：

```bash
GUAARDVARK_REPO_URL=https://github.com/Kwik-Dev/guaardvark.git \
GUAARDVARK_BRANCH=cloud-plus \
curl -fsSL https://raw.githubusercontent.com/Kwik-Dev/guaardvark/cloud-plus/install.sh | bash
```

知っておくべきこと：

- **`GUAARDVARK_BRANCH` は「検証済みのリリースではなく、このブランチまたはタグをインストールする」という意味であり、これによってこのフォークのインストールが可能になります。** このフォークの `origin` には **リリース用のタグが一切公開されていない** ため（`git ls-remote --tags origin` は空で、アップストリームには32個あります）、この変数がないと、インストーラーはアップストリームを静かにインストールするのではなく、*"Could not read the list of releases"* というエラーで停止してしまいます。エラーが明示的に表示されることは望ましい結果ですが、予期していない場合はネットワークエラーのように見える可能性があります。
- これを使用すると、ブランチは新規クローン時のみ反映されます。同じコマンドを再度実行しても、既存のチェックアウトには `git pull --ff-only` の影響しかありません。チェックアウトを手動で移動させるには、こちらを参照してください： `git -C ~/guaardvark fetch origin && git -C ~/guaardvark checkout cloud-plus`。
- **`cloud-plus` ツリー上で `GUAARDVARK_BRANCH` を使用せずに再実行しないでください。** その場合、リリースパス（`update_release()`）が実行され、最新のタグを取得した上で、そのタグで **detached HEAD** 状態のチェックアウトが行われます。これは、`cloud-plus` からアップストリームのコードへと、クラウドプロバイダーなどを含め、静かに移行してしまうフォークインストールの場合に起こります。復旧方法： `git -C ~/guaardvark checkout cloud-plus`
- **シャロークローン（shallow-clone）**（`--depth 1`）として実行されるため、上記の`upstream/main..cloud-plus`コマンドには読み取るべき履歴がありません。通常の`git clone`であれば、完全な履歴が保持されます。
- **アップデートについて：** リリース版としてインストールしている場合は、自身でアップデートを行います（Settings → Updates、または `guaardvark update`）。ブランチとしてインストールしている場合は、上記の `git pull --ff-only` と同じコマンドを再度実行するか、チェックアウト時に単に `git pull` を行うことでアップデートできます。どちらの方法でも、今回目的としているリリース・タグへ移行することはありません。

### フォークのデフォルト設定: `.env.cloud`

`start.sh`を実行すると、素の`.env`が生成されます。クラウドチャットのエンドポイントとそれに関連する同意ペア、メモリーゲート、ComfyUIのオプトインといったフォークのデフォルト設定は、コミット済みのサンプル内に含まれています：

```bash
cp .env.cloud .env      # placeholders only; fill in the values you need
```

編集するのではなくコピーを使用してください。また、追跡対象の `.env.cloud` に実際の認証情報を絶対に入力しないでください。

後続のプロセスを信頼する前に、**インストールが正しく完了しているか確認してください**：

```bash
B=${GUAARDVARK_URL:-http://localhost:5055}      # 5000 on Linux
curl -s $B/api/health                           # {"status":"ok", ...}
curl -s $B/api/plugins/status                   # per-plugin state map
curl -s $B/api/settings/profile                 # workstation | creator
```

`GET /api/plugins/status`に関する事項：生成には`comfyui`、音声/音楽/FXには`audio_foundry`、アップスケーリングには`upscaling`、LoRAトレーニングには`lora_trainer`が必要です。プラグインが無効になっているルートは**503**エラーを返しますが、これはバグではありません。

## 11. 主要な `.env` 変数

フォークの処理が影響を与える変数を、関心事ごとにグループ化したものです。コミット済みのサンプルは `.env.cloud` にあります。

### コア / ランタイム

| 変数 | 目的 |
|----------|---------|
| `GUAARDVARK_ROOT` | リポジトリのルートをアンカー（基準点）とし、すべてのストレージ、ログ、バックアップのパスはそこから派生します。 |
| `GUAARDVARK_MODE` | 実行モード: `default` または `test` |
| `DATABASE_URL` | Postgresの接続文字列 |
| `REDIS_URL` | Celeryおよびソケット用のRedis接続 |
| `SECRET_KEY` | Flaskのセッション/シークレットキー |
| `FLASK_PORT` / `VITE_PORT` | バックエンドとフロントエンドのポート |

### LLM / クラウドルーティング

| 変数 | 目的 |
|----------|---------|
| `GUAARDVARK_DEFAULT_LLM` | デフォルトのチャットモデル |
| `GUAARDVARK_OPENAI_API_KEY` / `_BASE_URL` / `_MODEL` | OpenAI互換プロバイダー — チャットの頭脳をホストされたエンドポイントに向けることで、ローカルメモリに巨大なLLMを保持せずに済みます。`_BASE_URL`は**必須**です（デフォルトの`api.openai.com`は適用されません）。ローカルのvLLM/Ollamaを使用する場合は、キーの設定は任意です。これらを構成することはあくまで**機能**の有効化であり、マスタースイッチとプロバイダーの選択も「Yes」にする必要があります。 |
| `MISTRAL_API_KEY` | オプションのMistralプロバイダー（マルチプロバイダー・エスカレーション）。キーに `GUAARDVARK_` プレフィックスは付与されません。キーは `MISTRAL_API_KEY` (`backend/config.py`) として読み取られますが、モデルとベースURLにはプレフィックスが**付与されます**。 |
| `GUAARDVARK_MISTRAL_MODEL` / `GUAARDVARK_MISTRAL_BASE_URL` / `GUAARDVARK_MISTRAL_TIMEOUT` | Mistralモデル、エンドポイント、およびリクエストのタイムアウト |
| `GUAARDVARK_CLOUD_MODELS_ENABLED` / `GUAARDVARK_LLM_PROVIDER` | 環境から同意（consent）とプロバイダー（provider）を固定します（`true`/`false`; `ollama`/`openai`/`mistral`）。設定した場合、それらは保存されているDBの行よりも優先されます。設定を解除すると、Settingsのトグルが適用され、新規インストール時は完全にローカルの状態が維持されます。 |
| `OLLAMA_BASE_URL` | ビジョン分析、埋め込み、およびローカルチャットのフォールバック用Ollamaエンドポイント。 |
| `OLLAMA_API_KEY` | リモートまたはクラウド上のOllamaエンドポイント用のBearerトークン。 |
| `GUAARDVARK_EMBEDDING_MODEL` | RAG用の埋め込みモデル |
| `GUAARDVARK_CLAUDE_API_ENABLED` / `_MODEL` / `_MAX_TOKENS` / `_TOKEN_BUDGET` / `_ESCALATION_MODE` | オプションの「Uncle Claude」によるガード / エスカレーション |
| `GUAARDVARK_ESCALATION_PROVIDER` / `_BASE_URL` / `_API_KEY` / `_MODEL` | `smart`/`always` モードのアップスケーリング・プロバイダー：`auto`、`anthropic`、または OpenAI 互換のエンドポイント。 |

### ComfyUI / 画像生成

*fork-only* と記されているものを除き、これらはすべて 3.6–3.9 以降のアップストリームのものです。

| 変数 | 目的 |
|----------|---------|
| `GUAARDVARK_COMFYUI_DIR` | ComfyUIの共有モデルホーム（例：`~/ComfyUI-Shared`） |
| `GUAARDVARK_COMFYUI_URL` | ComfyUI エンドポイント (デフォルト `http://127.0.0.1:8188`) |
| `GUAARDVARK_COMFYUI_VENV` | ComfyUIのvirtualenvパス |
| `GUAARDVARK_COMFYUI_IDLE_TIMEOUT` | ComfyUIが解放されるまでのアイドルタイムアウト（ビデオルーターのみ）。 |
| `GUAARDVARK_COMFYUI_MODEL_FREE_DELAY_S` | **フォークのみ。** `POST /free`（デフォルトは`120`、`0`で無効化）を介して、ComfyUIの常駐モデルがアンロードされるまでのアイドル秒数です。サーバーを停止させる上記のアイドル*タイムアウト*とは異なります。 |
| `GUAARDVARK_COMFYUI_ENGINE_CACHE_TTL` | ライブ `/object_info` エンジンリストをキャッシュする秒数（デフォルトは `5`） |
| `GUAARDVARK_COMFYUI_LORAS_DIR` | Cast LoRAsがシンボリックリンクされている、実行中のComfyUIの`models/loras`へのパス。 |
| `COMFYUI_OUTPUT_DIR` | ComfyUIの出力ディレクトリ |
| `GUAARDVARK_ZIMAGE_USE_COMFYUI` | オプトインフラグにより、Z-ImageをCUDA専用のオフラインパスではなく、ComfyUI経由でルーティングします。Apple Siliconをご使用の場合は必須となります。 |
| `GUAARDVARK_ZIMAGE_UNET` / `_CLIP` / `_CLIP_TYPE` / `_VAE` | Z-Image ComfyUIグラフアセット |
| `GUAARDVARK_ZIMAGE_SAMPLER` / `_SCHEDULER` | Z-Image サンプラー/スケジューラー |
| `GUAARDVARK_ZIMAGE_SHIFT` | Flow-matching shift（デフォルト `3`） |
| `GUAARDVARK_ZIMAGE_CFG` | ガイダンスが1.0未満の場合に使用されるCFG（デフォルトは `1.0`） |

### RunPod / LoRA トレーニング

| 変数 | 目的 |
|----------|---------|
| `GUAARDVARK_RUNPOD_API_KEY` | リモートLoRAトレーナー用のRunPod APIキー |
| `GUAARDVARK_RUNPOD_ENDPOINT_ID` | RunPod serverless エンドポイント ID |
| `GUAARDVARK_RUNPOD_MAX_JOB_SECONDS` | トレーニングジョブのハードシーリング（上限設定） |
| `GUAARDVARK_RUNPOD_POLL_INTERVAL` | ジョブの完了を待機している間のポーリング間隔 |
| `GUAARDVARK_RUNPOD_OUTPUT_BUCKET` | 学習用アーティファクト保存用のS3/R2バケット |

### Whisper / オーディオ

| 変数 | 目的 |
|----------|---------|
| `GUAARDVARK_USE_WHISPER_SERVER` | 外部の `whisper.cpp` サーバーを経由してSTTをルーティングするためのオプトインフラグ。 |
| `GUAARDVARK_START_VOICE_STACK` | Discord plugin を使用して外部の pi-omni ボイススタックを起動するためのオプトインフラグです。 |
| `GUAARDVARK_WHISPER_SERVER_BIN` | `whisper-server` バイナリへのパス |
| `GUAARDVARK_WHISPER_SERVER_MODEL` | whisperモデルへのパス |
| `GUAARDVARK_WHISPER_SERVER_PORT` / `_URL` | サーバーのポートとURL |

### ビデオ / GPU / Ollama

| 変数 | 目的 |
|----------|---------|
| `GUAARDVARK_VIDEO_BACKEND` | どのAIビデオバックエンドを使用してレンダリングするかを選択してください：`auto` (デフォルト)、`comfyui`、または`offline` (diffusers) です。`ffmpeg` は値では**ありません**。FFmpegの静止画からビデオへのパスは、独自のルート（`POST /api/batch-video/ffmpeg/stills`）およびVideo Genページの独自の入力モードとして存在しており、バックエンドの選択は不要です。 |
| `GUAARDVARK_GPU_IDLE_TIMEOUT` / `_EVICTION_GRACE` / `_QUALITY_TIER` | GPUの退避（エビクション）とクオリティティアリング |
| `GUAARDVARK_SWAP_HARD_MAX_GB` | スワップのハードブロックのしきい値を上げます（デフォルトは `8` GB）。 |
| `GUAARDVARK_CHAT_KEEP_ALIVE_CPU` / `_GPU`, `GUAARDVARK_EMBED_KEEP_ALIVE_CPU` / `_GPU` | モデルのキープアライブ制御 |
| `GUAARDVARK_MCP_ENABLED` / `_SERVERS` / `_TIMEOUT` | MCPサーバーの設定 |
| `OLLAMA_KEEP_ALIVE` / `_MAX_LOADED_MODELS` / `_NUM_CTX` / `_NUM_PARALLEL` / `_KV_CACHE_TYPE` / `_FLASH_ATTENTION` | ローカルモデルを使用する場合のOllamaチューニング |

ストレージディレクトリ（`GUAARDVARK_STORAGE_DIR`, `_OUTPUT_DIR`, `_UPLOAD_DIR`, `_CACHE_DIR`, `_LOG_DIR`, `_BACKUP_DIR`, `_CONTEXT_DIR`）はすべて`GUAARDVARK_ROOT`から派生しています。

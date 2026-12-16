---
title: スクリーンショット付き機能ガイド
weight: 40
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 4ba074514dd4ff83
translated_at: "2026-12-16"
---

セルフホスト型でオフラインファーストなAIワークステーション、Guaardvarkのビジュアルウォークスルーです。キャプチャされた順に並んだ31枚のスクリーンショットをご覧ください。

> `Kwik-Dev/guaardvark` フォークから取得した [`docs/GUAARDVARK_GUIDE_SCREENSHOTS.md`](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/GUAARDVARK_GUIDE_SCREENSHOTS.md) のローカルコピーです。オリジナルおよびそのフル解像度の画像は、常にリポジトリ内に保存されます。
>
> 31画面はアプリの大部分ではありますが、すべてではありません。バージョン3.4〜3.9で上流に追加された以下のページは、まだキャプチャに含まれていません：Image Edit、Image→3D、VarkVid、Voice chat (camera)、Upscaling、Infographic、Video→GIF、Training、Upload、Content Library、WordPressのサイト/ページ、ソーシャルアカウント/投稿、およびAgentsのmemory / MCP / self-improvementのサブページです。これらは元のガイドでも同様に不足しているため、このページを編集するのではなく、キャプチャを再生成することが解決策となります。

---

<div style="page-break-after: always;"></div>

## 1. ダッシュボード

![Dashboard](../img/dashboard.png)

Guaardvark ダッシュボードは、React/Vite で構築された Web UI のランディングページです。システムの稼働状況、実行中のジョブ、最近のアクティビティに加え、チャット、エージェント、メディア生成、ツール、プラグインといった主要な機能へのクイックアクセスを、一目で確認できます。Settings から、複数のテーマ（Dark Gray、Light、Guaardvark、Fallout、Vader、Elon's Musk）を選択可能です。

<div style="page-break-after: always;"></div>

## 2. チャット

![Chat](../img/chat.png)

チャット画面は、guaardvarkの主要な対話インターフェースです。すべてのメッセージは、3段階の**AgentBrain**ルーターを経由します：**Reflex**（パターンマッチング、100ms未満、LLM呼び出しなし）→ **Instinct**（事前準備済みのシングルショット）→ **Deliberation**（完全なReACTツール使用ループ）の順に処理されます。ローカルのOllamaモデルとチャットすることも、クラウドプロバイダー（Mistral、OpenAI互換）へルーティングすることも可能です。回答に対して「👍」を送ることで、メモリシステム用の**Lesson Pearl**が保存されます。

<div style="page-break-after: always;"></div>

## 3. コードエディタ

![Code Editor](../img/code-editor.png)

ブラウザ上で直接ファイルを閲覧・編集できる、**Monaco** ビルトインコードエディタです。エージェントツールのエコシステムと統合されており、AIアシスタントがワークスペース内のファイルを読み取り、書き込み、パッチを適用することを可能にします。エディタは主要なすべての言語の構文ハイライトをサポートしており、セルフインプルーブメントエンジンが提案する修正を表示するためのインターフェースとして使用されます。

<div style="page-break-after: always;"></div>

## 4. ドキュメント (RAG)

![Documents](../img/documents.png)

**Documents**画面では、RAG（検索拡張生成）パイプラインを管理します。CLIまたはこのUIから`/ingest <path>`を使用して、ファイルやディレクトリをインデックスできます。Guaardvarkは、ASTを認識したコードチャンク分割とエンティティ抽出を行うことで、ハイブリッドな**BM25 + vector**ストアを構築します。インデックスされたドキュメントは、チャットエージェントが回答の根拠として利用できる検索可能なナレッジとなります。これはローカルのOllamaエンベディングを介して、完全にオフラインで動作します。

<div style="page-break-after: always;"></div>

## 5. 画像生成

![Image Generation](../img/images.png)

内蔵のdiffusersパイプライン（**Z-Image Turbo**、**SDXL**）を使用してオフラインで画像を生成するか、FLUXやその他のエンジンを利用するために**ComfyUI**へルーティングします。プロンプト、解像度、バッチ数、顔や解剖学的設定などのコントロールが可能です。Apple Siliconを使用している場合は、`GUAARDVARK_ZIMAGE_USE_COMFYUI=1`を設定することで、CUDA専用のダウンロードパスではなく、ComfyUIサーバー経由でZ-Image生成を行うようにルーティングできます。

<div style="page-break-after: always;"></div>

## 6. 注意事項

![Notes](../img/notes.png)

自由なテキスト入力、知識のキャプチャ、そしてエージェントによる要約を保存できる、永続的なノート機能です。ノートは、重要度、信頼度、信頼の重み、ランクを備えた長期保存ストレージである **AgentMemory** という広範なメモリシステムと統合されており、RAGインデックス化されたドキュメントと一緒に検索することも可能です。

<div style="page-break-after: always;"></div>

## 7. 制作チーム

![Film Crew](../img/film-crew.png)

**Film Crew**は、guaardvarkが誇る主要なシーケンシャル・メディア・パイプラインです。5つのロール・エージェントが、ログラインを完成したビデオへと変換します：**Screenwriter** → **Casting** (LoRAの割り当て) → **Cinematographer** → **Storyboard** (キーフレーム生成) → **Editor** (タイムラインの組み立て)。レンダリングは中断した箇所から再開可能です。各ショットのクリップは完了した瞬間にデータベースに保存されるため、中断が発生しても、進行中のショットのみが失われるだけで、作品全体が失われることはありません。`/film-crew` UIから実行してください。

<div style="page-break-after: always;"></div>

## 8. キャスト / LoRA 管理

![Cast](../img/cast.png)

**Cast**画面では、Film Crewのキャスティング担当者が各ロールに割り当てる、**LoRA**モデルやストックキャラクターといったビジュアルアイデンティティを管理できます。パイプライン全体を通して同じLoRAシードを再利用することで、映画のすべてのショットにおいてキャラクターの顔の一貫性を保つことが可能です。ここでは、キャラクターライブラリのアップロード、閲覧、整理を行うことができます。

<div style="page-break-after: always;"></div>

## 9. キャストの詳細

![Cast Detail](../img/cast-1.png)

キャスト個別の詳細ビューです。LoRAのプレビュー画像、トリガーワード、関連メタデータ、および使用された映画やショットを確認できます。ここでは、Film Crewの制作物に視覚的な一貫性をもたらすキャラクターライブラリのキュレーションとブラッシュアップを行うことができます。

<div style="page-break-after: always;"></div>

## 10. ミュージックビデオ

![Music Video](../img/music-video.png)

**Music Video** ジェネレーターは、生成またはアップロードされたオーディオトラックと、**Wan 2.2 image-to-video** によって制作されたビデオクリップを組み合わせます。オーディオに基づいたクリップの選択、ビートに合わせたカット、プロンプトの強化を自動で行います。Film Crew と同様に ComfyUI パイプラインを介してレンダリングされ、中断しても再開が可能です。

<div style="page-break-after: always;"></div>

## 11. ビデオエディター

![Video Editor](../img/video-editor.png)

ビデオ、テキスト、オーディオのレーンを備えた、**Shotcut-liteのタイムラインエディタ**が内蔵されています。クリップのトリミング、配置、レイヤー化、エクスポートが可能で、Film Crewパイプラインの最終工程として、またあらゆるビデオプロジェクト向けのスタンドアロンエディタとして機能します。オーバーレイやトランジション、ダイレクトエクスポートにも対応しています。

<div style="page-break-after: always;"></div>

## 12. ビデオ生成

![Video Generation](../img/video.png)

**Wan 2.2**、**CogVideoX**、または **LTX** を使用して、オフラインで動画を生成できます。解像度、フレーム数、デノイジングステップ、フレーム補間、プロンプトの強化などのコントロールが可能です。Apple Silicon (MPS) の場合は、推奨されるデフォルト設定は **`wan22-5b`** (~9.5 GB VRAM) です。より負荷の高い A14B MoE モデルは、16 GB の CUDA カードを対象としています。

<div style="page-break-after: always;"></div>

## 13. 画像の一括生成

![Batch Images](../img/batch-images.png)

バッチ画像画面では、キャストのキーフレーム、ストーリーボード、またはアセットの一括作成など、単一のジョブで大量の画像を生成できます。プロンプトマトリックス、解像度、およびバッチパラメータを設定してください。ジョブはCeleryを介して非同期で実行され、画像が生成されるたびにメディアライブラリに保存されます。

<div style="page-break-after: always;"></div>

## 14. オーディオ / 音楽生成

![Audio](../img/audio.png)

**Audio Foundry**は、**ACE-Step**による楽曲のフル生成、**Stable Audio Open FX**による効果音の生成、そして**Chatterbox**、**Kokoro**、または**Piper**によるニューラル音声の生成を行います。ボイスクローニングは、同意確認プロセスを経て利用可能です。出力はすべてオフラインで行われ、ローカルのメディアライブラリに保存されるため、ミュージックビデオや映画、あるいは単体での再生に活用できます。

<div style="page-break-after: always;"></div>

## 15. ビデオのテキストオーバーレイ

![Video Text Overlay](../img/video-text-overlay.png)

ビデオクリップにタイトル、キャプション、字幕、またはスタイリッシュなタイポグラフィなどのテキストオーバーレイを追加できます。フォント、サイズ、色、位置、タイミングを自由に設定可能です。これは書き出し前の最終仕上げのステップであり、ビデオエディターのタイムライン、または専用のオーバーレイツールから利用できます。

<div style="page-break-after: always;"></div>

## 16. クライアント

![Clients](../img/clients.png)

**Clients**画面では、クライアント（業務委託先となる組織や個人）の管理を行います。クライアントは、プロジェクト、ルール、およびファイル生成ジョブの範囲を定義します。クライアントごとにプロジェクト、推奨モデル、ルールのオーバーライドを設定できるため、単一のデータベースから複数の顧客に対して、1つのGuaardvarkインスタンスで対応することが可能です。

<div style="page-break-after: always;"></div>

## 17. プロジェクト

![Projects](../img/projects-1.png)

**プロジェクト**では、クライアントに関連する作業をグループ化できます。プロジェクトごとに、独自のRAGインデックス、ファイル生成ジョブ、ルール、およびエージェントのコンテキストが保持されます。プロジェクトを切り替えることで、エージェントの知識とツールの動作の範囲が再定義されるため、会話や生成プロセスを現在の作業内容に集中させることができます。

<div style="page-break-after: always;"></div>

## 18. ウェブサイト

![Websites](../img/websites.png)

ドメイン、ホスティングの詳細、CMSの種類、および生成テンプレートといったウェブサイトのエンティティを管理します。Websitesのデータは、バッチコンテンツエンジンである**FileGen**に供給されます。FileGenは、SEOを考慮したWordPress対応のページを生成できます。これには、競合他社のURLをスクレイピングしてキーワードや製品を抽出する機能が含まれており、生成されたコンテンツを同じ検索スペースへと誘導することが可能です。

<div style="page-break-after: always;"></div>

## 19. タスク

![Tasks](../img/tasks.png)

**Tasks**画面には、メディア生成、RAGインデックス作成、ファイル生成、自己改善実行、アウトリーチ配信など、システム全体の非同期ジョブが一覧表示されます。各タスクには、ステータス、進捗状況、および担当者が表示されます。タスクは**Celery**ワーカーによって実行され、バックエンドを再起動しても継続して実行されます。

<div style="page-break-after: always;"></div>

## 20. アウトリーチ

![Outreach](../img/outreach.png)

**ソーシャルアウトリーチ**は、デフォルトで監視機能が有効になっています。ドラフトは承認リストにキューとして蓄積され、人間の明示的な承認なしに投稿されることはありません。プラットフォームごとの投稿頻度制限、JSONL形式の監査トレイル、ペルソナの適用、そしてグローバルなキルスイッチがすべて利用可能です。設定によってオペレーターの識別を行うことで、複数のプラットフォームをサポートします（ハードコードは一切行いません）。

<div style="page-break-after: always;"></div>

## 21. ルールとプロンプト

![Rules](../img/rules.png)

LLMへの指示内容を制御する、宣言的な**プロンプトバンドル**です。ルールはレベル（`SYSTEM`, `PROJECT`, `CLIENT`, `USER_GLOBAL`, `USER_SPECIFIC`, `PROMPT`, `LEARNED`）とタイプ（コマンドルール、QAテンプレート、フィルター、フォーマット、システムプロンプト）ごとにスコープ化されています。固有の`command_label`を持つコマンドルールは、`/createfile`やCSV生成といった特定のタスク用のプロンプトとなり、実行時に注入されます。

<div style="page-break-after: always;"></div>

## 22. ツール

![Tools](../img/tools.png)

**ツールレジストリ**には、起動時に guaardvark が登録する約70個の `BaseTool` サブクラスが表示されます。各ツールには**カテゴリ**と、MCP のセキュリティ境界を形成するフラグ（`is_dangerous`, `requires_approval`）が付与されています。Tools 画面では、利用可能なツール、承認が必要なツール、および MCP サーバーを介して外部エージェントに公開されているツールを確認できます。

<div style="page-break-after: always;"></div>

## 23. エージェント (Agent Vision Control)

![Agents](../img/agents.png)

**Agent screen**（Agent Vision Control）を使用すると、AIエージェントが「画面キャプチャ → ビジョンモデルによる分析（`box_2d`のクリック座標を出力） → 判断 → 実行」という「見て、考えて、動く」ループを通じて、**実際のデスクトップを認識し、操作する**ことが可能になります。アクションの語彙には、click、right_click、double_click、drag、hover、type、hotkey、scroll、move、wait、navigate、doneが含まれます。また、クローズドループの**ServoController**が、各クリックの照準合わせ、検証、および補正を行います。

> 注意：マーキス画面のエージェントは Linux の仮想デスクトップ（Xvfb + XFCE）上で動作します。macOS では、デフォルトでこのパスは無効になっています。

<div style="page-break-after: always;"></div>

## 24. ファイル生成

![File Generation](../img/file-generation.png)

**FileGen**エンジンは、テンプレートとプロンプトを使用して、CSV、JSON、Markdown、WordPressのページといった構造化されたコンテンツを大規模に生成します。各ジョブはプロジェクトとクライアントごとに管理され、RAGによる知識の活用や、SEO対策のための競合URLのスクレイピングを組み込むことが可能です。ジョブはCeleryを介して非同期で実行されます。

<div style="page-break-after: always;"></div>

## 25. Swarm

![Swarm](../img/swarm.png)

**Swarm Orchestrator**は、最大N個のコーディングエージェントを個別の**git worktree**内で並列実行し、依存関係を考慮したコンフリクト検知とテスト検証を行ってからマージします。バックエンドは、`claude`（Claude Code、クラウド）または`cline`（ローカル、`ollama/gemma4:e4b`）から選択可能です。Flight Modeはオフライン状態を自動検知し、ローカル環境へとフォールバックします。操作は`/swarm` UIまたは`swarm_cli.py launch`コマンドで行います。

<div style="page-break-after: always;"></div>

## 26. 自動リサーチ

![Autoresearch](../img/autoresearch.png)

**RAG Autoresearch**は、バックグラウンドでエージェントを実行し、インデックス化されたナレッジベースを継続的に改善します。手動での `/ingest` を必要とせず、新しいドキュメントの発見、取り込み、チャンク分割を自動で行います。これはCelery beatジョブとして実行され、ドキュメントコーパスの増加に合わせてRAGストアを常に最新の状態に保ちます。

<div style="page-break-after: always;"></div>

## 27. プラグイン

![Plugins](../img/plugins.png)

**Plugin Manager**は、guaardvarkのGPUサービス・サイドカーを検出し、制御します。各プラグイン（ComfyUI、Swarm、Discord、Audio Foundryなど）には、id、ポート、VRAM予測値、およびエンドポイントを含む`plugin.json`のマニフェストが含まれています。マネージャーは各プラグインの起動、停止、およびヘルスチェックを行います。また、**System Resource Orchestrator**がVRAMの割り当てを仲裁することで、負荷の高いプラグイン同士やOllamaがリソースを奪い合わないように制御します。

<div style="page-break-after: always;"></div>

## 28. コネクション (インターコネクター)

![Connections](../img/connections.png)

**Interconnector**は、チャット履歴、学習内容（自己改善による修正）、画像、ファイル、バックアップ、およびハードウェアプロファイルといったデータを、複数のGuaardvarkインスタンス間で同期します。エンティティやファイルのバッチを承認ゲートを介してブロードキャストし、セーフティ・ディレクティブ（安全指令）をプッシュします。これはデータ同期と制御のレイヤーであり、各ノードのHTTP API / MCPと組み合わせることで、ソフトウェアロボットのフリート（群）の運用を可能にします。

<div style="page-break-after: always;"></div>

## 29. 承認

![Approvals](../img/approvals.png)

**Approvals** キューは、2つのセーフティクリティカルなシステムに対する人間による承認ゲートとして機能します。一つは**outreach drafts**（明示的な承認がない限り投稿されません）、もう一つは**self-improvement fixes**（提案されたすべてのコード変更は、適用前にレビュー用のステージとして `PendingFix` に用意されます）です。このキューでは、保留中の項目、承認または拒否された項目、および監査トレイルを確認できます。

<div style="page-break-after: always;"></div>

## 30. システムマップ

![System Map](../img/system-map.png)

**System Map**は、コードベース全体を可視化するGuaardvarkの「X線写真」です。依存関係グラフ、到達可能性分析、ツールグラフ、そして検出結果のビューを提供します。`backend/services/system_mapper/`によって生成されるこのマップは、影響範囲（ブラスト半径）を正確に把握するための決定的な手段となります。何が何に依存しているのか、何にアクセス可能なのか、そしてリスクがどこに潜んでいるのかを明らかにします。コードの改善や大規模なリファクタリングを行う前の準備として非常に有用です。

<div style="page-break-after: always;"></div>

## 31. 設定

![Settings](../img/settings.png)

**Settings**画面は、ワークステーション全体のコントロールパネルです。**Model Management**（マスタースイッチ、プロバイダー選択、Ollama / Mistral / OpenAI互換モデルのドロップダウン）、**Theme**の選択、**MCP**の設定、**Uncle Claude**のエスカレーション設定、**self-improvement**のトグル（`self_improvement_enabled`、`codebase_locked`、`self_improvement_apply_enabled`）、およびシステム全体のデフォルト設定を管理できます。すべての変更はデータベースに保存され、次回の再起動時（またはサポートされている場合は即時）に適用されます。

<div style="page-break-after: always;"></div>

---

*機能ガイドはここまでです。全31画面をキャプチャした時間順に並べています。まだキャプチャされていないページについては、冒頭の注記を確認してください。テキストのリファレンス全文（オリジナルリポジトリで最新の状態に保たれています）については [GUAARDVARK_GUIDE.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/GUAARDVARK_GUIDE.md) を、システム設計については [docs/ARCHITECTURE.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/ARCHITECTURE.md) を参照してください。*

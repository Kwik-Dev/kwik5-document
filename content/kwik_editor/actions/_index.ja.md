---
title: アクション
weight: 75
pre: "<b></b>"
chapter: true
summary: "アクション：コマンドパネル、アクションが保存されるJSON形式、およびエディタで利用可能な74種類のコマンド。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: bf04d64c55173338
translated_at: "2026-12-16"
---

**アクション**とは、1つのページに属するコマンドの名前付きリストのことです。下のパネルでそのリストを作成します。このセクションでは、エディタで追加可能なすべてのコマンドについて解説しています。

## アクションとは何か

アクションは、それが作用するページの隣にJSON形式で保存されます。

```
Solar2D/App/<Book>/models/<page>/commands/<action>.json
```

```json
{"actions":[{"command":"animation.play","params":{"_target":"","target":"rect_0_linear"}}],"name":"play"}
```

`command` は `<class>.<verb>` であり、以下のカタログの特定の 1 行を指します。`params` はその行に関連付けられた値です。複数のコマンドを含むアクションを実行すると、`actions` に追加された順序で複数のエントリが保存されます。したがって、`Solar2D/App/<Book>/models/<page>/commands/` には各ページの各アクションにつき 1 つのファイルが保持されます。

## パネル

上部バーのアクションアイコンをクリックすると、開いているページの操作パネルの表示/非表示を切り替えられます。構成要素（`kwik/editor/action/index.lua`, `views`）は以下の通りです：

| パーツ | 概要 |
|---|---|
| アクションテーブル | ページの操作 — **新規作成**と**編集**を各1行で表示 |
| `commandView` | パレット：コマンドクラスごとに1行で表示され、カタログのグループに従って分類されます。 |
| `commandbox` | パレットで選択したクラスのエントリ |
| actionCommandTable | オープンアクションに含まれているコマンドを、1行ずつ表示します。 |
| プロパティ一覧 | 選択されたコマンド行のパラメータ |
| **削除** / **保存** / **キャンセル** | オープンアクションを実行します |

<img src="{{< ref-img "./img/action-panel.png" >}}" width="960" class="popup-image">

`commandView`でクラスを選択すると、`commandbox`にそのクラスのエントリが表示されます。エントリを選択すると、それがアクションに追加され、プロパティテーブルにパラメータが表示されます。カタログ内で`_target`とマークされているパラメータは、コマンドテンプレート内で`{{target}}`として置換されます。

**Save** を押すまで、内容は書き込まれません。それまではパネル上でメモリ上のモデルを編集している状態であるため、パネルのスクリーンショットはテンプレートではなく、*保存済み*のアクションのスクリーンショットとなります。

## コマンドカタログ

クラスとそのコマンドは `resources/template/commands/model.lua` (`M.menu` → `M.commands`) に定義されています：**23のクラスに74のコマンド**が含まれています。現在ご覧いただいているセクションでは、それぞれの詳細を解説しており、各コマンドのページは、そのコマンドの props テーブルのキャプチャで締めくくられています。

### トップレベルクラス

| クラス | コマンド |  |
|---|---|---|
| [アニメーション](Animation/) | 5 | 一時停止、再生、ランダム再生、順次再生、再開 |
| [オーディオ](Audio/) | 11 | フェード、フェードアウト、ミュート/解除、一時停止、再生、録音、再開、巻き戻し、マスター音量を設定、音量を設定、停止 |
| [画像](Image/) | 1 | 編集 |
| [レイヤー](Layer/) | 2 | frontBack, showHide |
| [ページ](Page/) | 4 | autoPlay, gotoPage, reload, showHideNavigation |

### 操作方法

| クラス | コマンド |  |
|---|---|---|
| [アクション](Controls/action/) | 3 | 再生、ランダム再生、順次再生 |
| [条件](Controls/condition/) | 6 | __if, __if_, _else, _elseif, _elseif_, _end |
| [ループ](Controls/loop/) | 5 | _for_next, _for_pairs, _repeat, _until, _while |
| [外部コード](Controls/code/) | 1 | コード |
| [言語](Controls/language/) | 1 | 設定 |
| [タイマー](Controls/timer/) | 4 | キャンセル、作成、一時停止、再開 |
| [Variable](Controls/variable/) | 2 | editVar, restartTrackVars |

### インタラクション

| クラス | コマンド |  |
|---|---|---|
| [Button](Interactions/button/) | 1 | オン/オフ |
| [Canvas](Interactions/canvas/) | 4 | ブラシ、消しゴム、やり直し、元に戻す |
| [スクリーンショット](Interactions/screenshot/) | 1 | （※文脈が不明なため、一般的なソフトウェア製品の文脈で想定される訳をいくつか挙げます。もし特定のボタンや機能の名称である場合は、詳細をご提示ください。） * **（動作として）取得する / 取り込む** * **（スクリーンショットなどを）撮る** * **（時間などが）かかる** |

### 置換

| クラス | コマンド |  |
|---|---|---|
| [カウントダウン](Replacements/countdown/) | 3 | 再生、リセット、停止 |
| [フィルター](Replacements/filter/) | 4 | キャンセル、一時停止、再生、再開 |
| [マルチプライヤー](Replacements/multipliers/) | 2 | 再生、停止 |
| [パーティクル](Replacements/particles/) | 2 | 再生、停止 |
| [スプライト](Replacements/sprite/) | 2 | 一時停止、再生 |
| [動画](Replacements/video/) | 6 | ミュート/ミュート解除、一時停止、再生、再開、巻き戻し、シーク |
| [Web](Replacements/web/) | 1 | 移動 |

### 物理演算

| クラス | コマンド |  |
|---|---|---|
| [物理演算](physics/) | 3 | applyForce, gravity, setBodyType |

パネルの `Replacements > ReadMe` 行にはコマンドが定義されていないため、ここにはページが存在しません。

## コマンドページを表示しています

各ページには、カタログの記載通りにコマンド名が記され、`resources/template/commands/model.lua` のデフォルト値を用いたパラメータ一覧、およびそのコマンドが実際に実行される2つの場所が記載されています。これにより、カタログと実行時の差異を曖昧にすることなく、正確に記録することができます。

- `pageX/actionX.lua` — テンプレート。つまり、置換されるプレースホルダー（`{{target}}`）のことです。
- `kwik/commands/kwik/*Action.lua` — メソッドとその引数の順序

サンプルプロジェクトをドキュメント化しているページには、保存された `Solar2D/App/<Book>/models/<page>/commands/<action>.json` も引用されています。

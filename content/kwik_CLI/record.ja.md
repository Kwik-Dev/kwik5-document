---
title: "録画"
chapter: true
weight: 14
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 0c0fa91320dda384
translated_at: "2026-12-16"
---

> **ステータス：実装および検証済み。** `kwik record` (SPEC.md §25) に基づき、プラグインの `kwik/server/` によってキャプチャルートが提供され、`kwik test test/e2e --record` でエンドツーエンドの統合が完了しています。

`kwik record` は、実行中の Simulator を動画として記録します。Simulator 内でフレームキャプチャのループを開始して待機し、停止した後、`ffmpeg` を使用してフレームを `.mp4` に組み立てます。

OSの画面収録の許可を必要とせず、ウィンドウの枠組み（ウィンドウ・クローム）も表示されません。手動での操作はもちろん、エンドツーエンドの仕様に基づいた検証も可能です。そのため、アニメーションやインタラクションを後からレビューしたり、AIで分析したりすることができます。

```text
kwik record [path] [--out <file>] [--url <base>] [--book <b> --page <p>]
                   [--fps <n>] [--seconds <s> | --frames <n>]
                   [--keep-frames] [--timeout <s>] [--force] [--stop] [--json]
```

エイリアス: `rec` → `record`

```bash
$K record test/sample-books --book animation --page blink --fps 15 --seconds 3 --out /tmp/blink.mp4
$K record --stop                         # stop and report a hand-run recording (no assembly)
$K record --book animation --page blink --frames 60 --keep-frames --json
```

## なぜキャプチャがSimulatorの内部で行われるのか

OSルート（`screencapture`）を使用するには、画面収録の許可とウィンドウIDが必要であり、デスクトップ全体をキャプチャします。CLIから`/api/screenshot`をポーリングすると、フレームごとに1回のHTTPラウンドトリップが発生します。

シミュレーターがタイマーに従って**独自の**フレームをキャプチャします（これは `screenshot` が使用するものと同じ `display.captureScreen` + `display.save` のペアです）。その後、CLI が停止のタイミングを確認し、ディスクからフレームを読み取ります。新しい Solar2D API は必要ありません。

## プラグインのルート

```
GET    /api/recording/start?fps=<n>&maxFrames=<n>[&force=1]  -> {id, dir, pattern, fps, frame}
GET    /api/recording/stop                                    -> {id, dir, pattern, fps, frames}
GET    /api/recording/status                                  -> {recording=true, id, frame, maxFrames}
DELETE /api/recording                                         -> {removed=true}
```

- `start` refuses with `{error="already recording", …}` while one is running, unless `force=1` (cancel and restart). `maxFrames` is mandatory and capped (1800).
- `stop`はタイマーを停止し、フレーム数、**絶対**パスのディレクトリ、およびファイル名パターンを報告します。シミュレーターを再起動すると実行中のレコーディングが失われますが、その場合はエラーではなく`frames=0`が報告されます。
- `status`を使用して、`kwik record --stop`で手動録画を検索して停止します。
- `DELETE` はフレームファイルを削除します。

フレームは `system.TemporaryDirectory` 内のフラットな名前（`<id>-frame-%05d.png`）の下に保存されるため、`mkdir` は不要です。また、CLI は `kwik.fs` を使用してそれらを直接読み取ります。

## フロー

1. プロジェクトが必要です。デフォルトでは `--out` は `<project>/.kwik/logs/recording.mp4` になります（`simulator.log` および `screenshot.png` の固定ディレクトリの慣習に従います）。
2. `--book` / `--page` の場合：まずページを選択してレンダリングしてください（シミュレーターが起動した直後の状態では、前のページが表示されます）。
3. `GET …/api/recording/start`.
4. `--seconds`（デフォルトは5）秒待機するか、あるいは`--frames`が報告されるまで待機します。ただし、最大待機時間は`--timeout`（デフォルトは期間 + 10秒）までとなります。
5. `GET …/api/recording/stop`.
6. `ffmpeg`でアセンブルします。
7. `--keep-frames`: `DELETE …/api/recording` が成立しない限り。

`--json` は `{path, frames, fps, requestedFps, seconds, bytes, frames_dir}` を出力します。

## `ffmpeg` アセンブリ

```
ffmpeg -y -framerate <fps> -i <dir>/<pattern> -c:v libx264 -pix_fmt yuv420p \
       -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" <out>
```

- `libx264` + `yuv420p` の幅と高さは**偶数**である必要があります。ステージのサイズは 480 × 295 なので、`scale` フィルターが必要です。
- `-framerate <fps>`は*入力*レートです。シミュレーターでフレームドロップが発生した場合でも、再生がリアルタイムで行われるよう、録画時のfpsと同じ値に設定されています。`--json`は`requestedFps`と実効`frames/seconds`の両方を報告しますが、**フレームドロップはエラーではありません**。
- デフォルトでは`.mp4`ですが、`--out`で終わる`.mov`を使用すると、mov形式のままH.264を維持できます。
- `ffmpeg` が 0 以外の値で終了した場合、終了コードは 3 となり、最後に stderr に出力された行が表示されます。

## 終了コード

**1** は使用中、**3** はサーバーまたは `ffmpeg` のエラー、**4** はサーバーに接続できない状態を示します。`ffmpeg` が見つからない場合は、フレームを**保持**した状態で終了コード 3 となり、ディレクトリ名が表示されます。

## ガードレール

- **フレーム数の上限** — `maxFrames`、`stop`、およびルートの絶対的な上限によって制限されます。シミュレーターの再起動は「フレームなし」を意味しており、エラーではありません。
- **`captureScreen`は同期処理で行われ、呼び出しごとにテクスチャを割り当てます。** 15 fpsが安全なデフォルト値です。60 fpsに設定するとフレームドロップが発生する可能性があります。
- 一度に1つの録音のみ可能です。
- **音声なし** — 対象外です。

## テストスイート内で

`kwik test test/e2e --record`はすべてのe2eページを記録します。`--record`（`--record-fps`：デフォルト15、および`--record-hold`：デフォルト2sを使用）により、e2eサポートレイヤーは各ページをその`kwik run`の周囲で記録し、停止、組み立て、そして`<project>/.kwik/logs/record/<page>.mp4`の書き込みを行います。

録画の失敗は**警告**であり、ページの失敗ではありません。通常のe2eの結果には影響しません。

## 次へ

- [スクリーンショット]({{% relref "/kwik_CLI/screenshot" %}}) — これの単一フレーム版
- [プロジェクトの実行]({{% relref "/kwik_CLI/run" %}}) — シミュレーターの起動と動作確認
- [トラブルシューティング]({{% relref "/kwik_CLI/troubleshooting" %}}) — エラーコード

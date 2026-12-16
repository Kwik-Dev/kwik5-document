---
title: "Audacity"
chapter: true
weight: 90
translation: machine
translated_model: gemma4:26b-mlx
source_hash: c3182f0f21dba362
translated_at: "2026-12-16"
---


https://manual.audacityteam.org/man/label_tracks.html


### Audacity

タイムコードファイルを作成するには、AudacityのLabel機能を使用してください。Audacityはこちらからダウンロードできます。 https://sourceforge.net/projects/audacity/

* オーディオファイルを開く
* マウスでタイムラインをドラッグして、波形範囲を選択します。
* トラック > 選択範囲にラベルを追加 (Macでは Command + B、Windowsでは Ctrl + B)
* ファイル > 書き出し
* ファイル > ラベルを書き出し

    {{<img src="./img/snowman 0014.jpg" width="450" class="popup-image">}}


    1. マウスを使用して、波形の一部を選択します（これは手動のステップであり、目的の単語を正しく選択できるまで繰り返す必要がある場合があります）。まずは最初の単語から始めてください。

    2. インターフェースの下部にある開始位置と終了位置を手動でメモするか、（推奨される方法として）Ctrl+B（Macの場合はCmd+B）をクリックしてください。

       You will see a Label Track created, allowing you to enter a label for the selection. Enter the word just spoken. If you are using the Enable word clicking feature, write the word without ANY punctuation or accent. For example, if your work is trés! write the label as tres.

    3. 単語全体がキャプチャされるまで、この手順を繰り返してください。

    4. 完了したら、File > Export Labels… を選択し、ファイルをプロジェクトフォルダ内に保存してください。

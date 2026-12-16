---
title: 入力テキストの置換
weight: 100
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 0022bb2f9174f7dd
translated_at: "2026-12-16"
---

入力テキストの置換

{{<img src="./img/icons/repInputColor_over.png" width="48" class="popup-image">}}


Text Input Replacement ウィンドウでは、元のレイヤーの内容に代わって表示されるテキスト入力フィールドを設定できます。例えば、レイヤーにある空白の長方形の画像を、最終的なプロジェクト内でテキスト入力フィールドに置き換えるといった使い方が可能です。置き換えたいレイヤーを選択し、Text input replacement をクリックしてください。以下のウィンドウが表示されます。

{{<img src="./img/2025-02-18-15-31-22.png" width="600" class="popup-image">}}

現在のレイヤーの内容に関する情報（位置とサイズ）がウィンドウの上部に表示されます。最終的なマップのサイズと、レイヤーの内容のサイズおよび位置を一致させることが重要です。

* inputType: キーボードの入力モードを以下のいずれかに設定します：

    [Solar2D doc inputType](https://docs.coronalabs.com/api/type/TextField/inputType.html)

    * デフォルト：すべてのアルファベット文字を含む標準的なキーボードを表示します。
    * number: 数字キーボードをフル表示します。
    * phone: 電話番号入力専用の数字キーボードを表示します。
    *  url: ウェブアドレス（URL）の入力専用キーが表示されたキーボードを表示します。
    * email: メールアドレスの入力に特化したキーボードを表示します。
    * no-emoji: 一般的なテキスト、数字、句読点には対応していますが、絵文字の入力はできません。

テキスト入力フィールドにユーザーが入力した値は、変数名を指定することで取得できます。または、dynamicTextを使用して表示することも可能です。

* 変数：値は Application Support ディレクトリに保存されます。

* dynamixText: 値をダイナミックテキストに自動的に反映できます

- [ ] TODO アクション onComplete (オプション): ユーザーが入力完了した後に実行するオプションのアクションを設定できます。
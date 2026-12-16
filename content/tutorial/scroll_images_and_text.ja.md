---
title: 画像とテキストのスクロール
weight: 30
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 75ff6a47760cc93a
translated_at: "2026-12-16"
---


機能の使い方を学びましょう：スクロールとテキスト置換について。サンプルページは interaction > scroll page に用意されています。

{{<img src="./img/2025-02-03-21-24-14.png" width="1600" class="popup-image">}}

## 画像をスクロール

1. グループを作成

エディターで新しいグループを作成します。rect1、rect2、rect3を新しいグループにまとめます。レイヤーテーブルで3つの長方形を選択し、「Project and Pages」から「Create Group」をクリックします。

{{<img src="./img/2025-02-03-21-27-46.png" width="1000" class="popup-image">}}

保存してください。名前は「group0」（自動的に割り当てられるデフォルト名）です。

{{<img src="./img/2025-02-03-21-29-38.png" width="1000" class="popup-image">}}

     * name: group0

1. スクロールウィジェットを作成する

   1. rect2 レイヤー 2 を選択。interaction > scroll

      {{<img src="./img/icons/intScrollColor_over.png" width="48" class="popup-image">}}

      {{<img src="./img/2025-02-04-16-23-34.png" width="400" class="popup-image">}}

中央にあるピンク色の長方形は、スクロールオブジェクトの表示領域です。
- rect2を選択し、kwikパネルのInteractionsからscroll objectをクリックします。

{{<img src="./img/2025-02-04-16-36-10.png" width="1600" class="popup-image">}}

rect2の幅と高さ、およびその位置を使用して、scrollWidgetを作成します。

- **"contents"** フィールドにグループ名を入力してください。**"group0"** という名前のグループを作成しましたので、こちらを使用しましょう。

> TODO: _type:group の場合、groupTable からグループを選択してください。レイヤー画像の場合、_type は **"layer"** になります。

{{<img src="./img/2025-02-04-16-38-10.png" width="600" class="popup-image">}}

    - ターゲット: "rect2",
    - type : "group",
    - 高さ : (自動設定)
    - 幅 : (自動設定)
    - area : "レイヤー",

        area: "page" is available if you want to use the entire page instead of a specified rectangle of a layer.

    - contents : "group0", <===== このフィールドを設定してください
    - hideBackGround : true,
    - horizontalScrollDisabled : false,
    - isActive : "true",
    - positionX : nil,
        scrollToPosition X
    - positionY : nil,
        scrollToPosition Y
    - verticalScrollDisabled : true,


完了しました。シミュレーターでプレビューを確認してください。

{{<img src="./img/2025-02-04-16-48-07.png" width="1600" class="popup-image">}}


----
## スクロールテキスト

スクロール可能なテキストを作成しましょう

{{<img src="./img/2025-02-04-17-20-05.png" width="1600" class="popup-image">}}

1. **"Article"** レイヤーを選択し、Replacement > Text Replacement をクリックします。

     {{<img src="./img/icons/repTextColor_over.png" width="48" class="popup-image">}}

     {{<img src="./img/2025-02-04-17-22-27.png" width="600" class="popup-image">}}


    - システムのネイティブフォントを使用

> チェックが入っていない場合、パブリッシュ時にKwikからカスタムフォントの場所を確認するメッセージが表示されます。


2. 再度 Article レイヤーを選択し、Interaction > Scroll をクリックします。

> テキスト置換により、テキストの色が変更されました。

{{<img src="./img/2025-02-09-15-08-19.png" width="1600" class="popup-image">}}

   1. スクロールウィジェットを作成する

   2. インタラクション > スクロール

      {{<img src="./img/icons/intScrollColor_over.png" width="48" class="popup-image">}}

   3.  タイプは**段落**です。
        {{<img src="./img/2025-02-09-15-31-30.png" width="600" class="popup-image">}}

   4. 記事の内容
       {{<img src="./img/2025-02-09-15-32-14.png" width="600" class="popup-image">}}

   5. 垂直スクロールを無効にする: **false**

      {{<img src="./img/2025-02-09-16-49-47.png" width="600" class="popup-image">}}

   6. 保存

       {{<img src="./img/Screenshot_2025-02-09.png" width="600" class="popup-image">}}


完了しました

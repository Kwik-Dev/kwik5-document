---
title: テキストの動的置換
weight: 90
translation: machine
translated_model: gemma4:26b-mlx
source_hash: f92d23e6841d1896
translated_at: "2026-12-16"
---

テキストの動的置換

{{<img src="./img/icons/repDynColor_over.png" width="48">}}

Dynamic Text Replacement ウィンドウを使用すると、関連付けられた変数の値が変更されるたびに、その内容が自動的に更新されるテキスト レイヤーを設定できます。


> ダイナミックテキストのレイヤーは、画像としてではなく実際のテキストとしてレンダリングされます。プラットフォームによってテキストのレンダリング結果が異なる場合があるため、ご注意ください。最終的なプロジェクトは、必ず実機でテストすることをお勧めします。

Dynamic Text機能を追加したいレイヤーを選択し、Dynamic text replacementをクリックしてください。

- 前提条件

テキスト文字列を保持する変数を作成します

{{<img src="./img/2025-02-17-13-42-55.png" width="600" class="popup-image">}}

- Properties

{{<img src="./img/2025-02-17-13-34-49.png" width="600" class="popup-image">}}

* 変数: このダイナミックテキストオブジェクトの値が格納される変数名を指定します。

* フォント：デフォルトはシステム標準のフォントです。特定のフォント名を使用する場合は指定してください。

   - [ ] TODO フォント選択ダイアログ

    External fonts may require some manual input. For more info, read the How to Use Custom Fonts from Solar2D documentation.

    Important: you must have the rights to use an external font. Kwiksher is not responsible for any font used in your projects.

* offsetX と offsetY: デバイスによってオフセット値が異なるため、最終的な動的テキストの正確な位置を調整してください。Solar2D シミュレーターで確認しながら、プロジェクトに最適な設定を見つけてください。


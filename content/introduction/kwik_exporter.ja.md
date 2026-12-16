---
title: "Kwik Exporter"
chapter: true
weight: 2
translation: machine
translated_model: gemma4:26b-mlx
source_hash: a8e27b5d3653888c
translated_at: "2026-12-16"
---

ステップ1とステップ2については、[the chapter top page](../introduction/index)に記載されています。

- ステップ 1 – Photoshop UXP Plugin (.ccx) をインストールする
- ステップ 2 – Photoshop で Kwik Exporter を使用する

### メニュー

1. メニュータブから Photoshop Files を選択します

    - 「Open」ボタンをクリックして、`.psd` ファイルが含まれているフォルダを選択してください。

      {{<img src="./img/2026-10-27-16-30-07.png" width="600" class="popup-image">}}

    - PSD ファイル名をクリックして開きます。

      {{<img src="./img/2026-10-27-16-30-49.png" width="600" class="popup-image">}}

    - Guide LayoutsはKwik_ATNアクションによって作成されますが、ご自身で作成したものを使用することも可能です。

      {{<img src="./img/2025-03-23-16-29-02.png" width="300" class="popup-image">}}

    - 設定タブ > ツール

      Safe area guidelines are also available.

      {{<img src="./img/2025-07-14-13-04-39.png" width="600" class="popup-image">}}

2. Solar2D プロジェクト

    Select the `App/{book}` folder where the Kwik exporter will create images and Lua files.

    {{<img src="./img/2025-07-14-13-12-09.png" width="600" class="popup-image">}}

### パブリッシング

1. 公開するPSDファイルを選択してください。**all** チェックボックスを使用してから「Publish」ボタンをクリックすることもできます。デフォルトでは、チェックを入れたファイルのみが公開されます。

{{<img src="./img/2026-10-27-16-31-53.png" width="400" class="popup-image">}}
  
  1. 公開ダイアログ

        {{<img src="./img/2025-03-23-16-34-23.png" width="400" class="popup-image">}}

      Due to a known Photoshop UXP bug, you should check that image export works before using scripts to automate export. If it doesn't work, restart Photoshop.

      To check, just try exporting a PNG manually:

      - レイヤーを選択して右クリックし、「Quick Export as PNG」を選択します。一度成功すれば、再度確認する必要はありません。

        {{<img src="./img/2025-03-23-16-38-23.png" width="400" class="popup-image">}}

      If export works, select "Publish" again and click **Continue** to publish the selected PSD files.

      Make sure to check the publish options and the App/book folder path.

      {{<img src="./img/2025-03-23-16-42-02.png" width="400" class="popup-image">}}

      The Kwik exporter processes the PSD files and layers, and shows a dialog when finished.

      {{<img src="./img/2025-03-23-16-47-50.png" width="300" class="popup-image">}}

 1. ロードシミュレーター

    You can open the Solar2D simulator with the **Load Simulator** button.

    {{<img src="./img/2025-07-14-13-18-08.png" width="600" class="popup-image">}}

    When prompted for permission, select "Allow".

    {{<img src="./img/2025-03-23-20-29-59.png" width="400" class="popup-image">}}

    #### Windows

      The root folder opens in File Explorer; open a terminal there and run
      **`kwik run`** to launch the Solar2D simulator.

      ```bat
      kwik run
      ```

> Windows環境では、Kwik Exporter (UXP extension) が Solar2D.exe を自動的に起動できません。

      {{<img src="./img/2025-07-17-16-22-04.png" width="600" class="popup-image">}}

    When the Solar2D Simulator opens, use Window > View As to change the skin to Kwik Editor Landscape or Portrait.

    {{<img src="./img/2025-03-23-20-47-38.png" width="600" class="popup-image">}}

---

 ### アクティブなドキュメント

{{<img src="./img/2025-07-14-13-19-35.png" width="600" class="popup-image">}}

  - **名前と不透明度の検証**

    Japanese katakana is converted to alphabet.

    Opacity zero is adjusted because Photoshop does not export transparent layers as PNG.

  - **エクスポートコード**

    Only exports Lua files.

  - **シーンをスキップ:** リストに含まれていないPSDファイルを開く場合に便利です。

      If unchecked, the scenes (pages) index is always updated with the list of Photoshop files (default behavior).

  - **画像をエクスポート**

    - （任意）Shiftキーを押したままにします

      Only exports the single selected layer when using **Export images** in Active Document.

    - レイヤー名が "-" (ハイフン) で始まる場合、コードや画像の書き出し対象から除外されます。

 ### レイヤーグループ

{{<img src="./img/2025-07-14-13-20-09.png" width="600" class="popup-image">}}

  - **結合解除**

    Select a layer group in the Layer panel to export each child layer individually.

  - **キャンセル**

    Cancel Unmerge.

  - **更新**

    If there is a subfolder with the same name as the layer group in App/book/assets/images/page, Unmerge is triggered. You can manually create subfolders and use the Refresh button.

---
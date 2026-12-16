---
title: "Kwik Exporter"
chapter: true
weight: 4
translation: machine
translated_model: gemma4:26b-mlx
source_hash: f290ab42c1e50b67
translated_at: "2026-12-16"
---

## Kwik Exporter パネル

これはPhotoshopにおけるKwik Exporter pluginのメインパネルです。

{{<img src="./img/2026-10-28-09-45-55.png" width="400" class="popup-image">}}

- ブックのパスをクリックすると、編集用の kwikconfig.json が表示されます。これにより、VS Code 上で PSD ファイルの順序を手動で変更できて非常に便利です。

{{<img src="./img/2026-10-28-09-42-59.png"  width="600" class="popup-image">}}

### 設定

{{<img src="./img/2025-07-18-16-03-41.png" width="400" class="popup-image">}}

### Photoshopファイル

リストの各行にはページの**サムネイルプレビュー**が表示されるため、長いブックでもファイル名の羅列ではなく、ページが連なっている様子として確認できます。プレビューは、`.psd`に埋め込まれているPhotoshopの画像から取得されます。スクリプトによって作成されたPSD（画像が埋め込まれていないもの）の場合、パネルはまず`<page>/thumbnail.png`を参照し、次に`<page>/art/`の下にあるプレートを参照します。プレビューが全く存在しない行には、空のプレースホルダーが表示されます。

プレビューは一度だけ読み込まれて `(path, size, mtime)` にキャッシュされます。20 MB を超える PSD ファイルなどの場合、UXP のファイル読み込みにはバイト範囲指定ができないため、再描画のたびにすべてのファイルを読み込むとパネルの動作が停止してしまいます。公開後は、変更があったファイルのみが再読み込みされます。

- **開く**

「Open」をクリックして、PSDファイルが含まれているフォルダを選択してください。デモプロジェクトには2つのサンプルPSDが含まれています。設定を保存するために `kwikconfig.json` ファイルが作成されます。

{{<img src="./img/2025-07-18-16-05-22.png" width="400" class="popup-image">}}

- リスト内のPSD名を**ダブルクリック**すると、Photoshopで開きます。

{{<img src="./img/2026-10-27-16-23-33.png" width="800" class="popup-image">}}

例えば、`sample-projects/SingleBook/photoshop` フォルダには以下が含まれています：

  - landscape.psd - portrait.psd - kwikconfig.json

    ```json
    {
      "name": "book single",
      "output": "../../Solar2D/src/App/book",
      "pages": [
        {"psd": "portrait.psd", "name": "portrait"}
      ],
      "ignored": [
        {"psd": "landscape.psd", "name": "landscape"}
      ]
    }
    ```

> 選択したフォルダ内に `kwikconfig.json` が自動的に作成されます。ここには、PSDファイルのリストとSolar2Dプロジェクトの出力パスが保存されます。

### `kwik.json` — パネルが開くフォルダ

`kwikconfig.json`はPSDフォルダの*内部*に存在し、そのフォルダの内容を記述します。一方、**`kwik.json`**はその逆の役割を果たします。これはパネル独自のUXPデータフォルダ内に存在し、起動時に**どの**プロジェクト、PSDフォルダ、またはブックを開くべきかをパネルに伝えます。

これによって、パネルのスクリプト実行が可能になります。これがないと、新しいパネルを使用する際にまずフォルダ選択のクリック操作が必要になりますが、スクリプトやエージェント、CIジョブではその操作を行うことができません。この機能があれば、その後にPhotoshopを起動するだけで、パネルが作業中のプロジェクトに自動的に読み込まれた状態になります。

手書きで入力する必要はもうありません。

```bash
kwik exporter config write      # this project → every panel data folder found
kwik exporter config            # show the file, and every folder searched
kwik exporter config clear      # forget it
```

```json
{ "version": 1, "updatedAt": "2025-…Z", "root": "/path/to/project",
  "psdFolder": "/path/to/project/photoshop", "book": "book",
  "bookFolder": "/path/to/project/Solar2D/App/book" }
```

必要なのは `root` だけです。残りの設定はパネルが自動で行います。パネルは2秒ごとにファイルを監視しているため、Photoshopを開いている状態でも `config write` が即座に反映されます。詳細は [Photoshop exporter]({{% relref "/kwik_CLI/exporter" %}}) のページ（`--data-dir`、`--storage`、バージョン/チャンネル検索）をご参照ください。

### Solar2D プロジェクト > ブックを選択

「book」フォルダには、エクスポートプラグインによってPhotoshopのレイヤーから保存された画像が格納されます。新しいSolar2Dプロジェクトを作成するか、既存のプロジェクトを選択してください。

{{<img src="./img/2025-07-18-16-08-52.png" width="400" class="popup-image">}}

- **ブックを選択**

PSDファイルを書き出す出力フォルダを選択してください。このフォルダは `App` ディレクトリ内に配置する必要があります。

{{<img src="./img/2022-07-23-20-16-18.png" width="300" class="popup-image">}}

### 公開

選択した PSD ファイルは `App/book` フォルダに公開されます。

{{<img src="./img/2025-07-18-16-12-11.png" width="400" class="popup-image">}}

- 「すべて」チェックボックス

リスト内のすべての PSD ファイルを選択します。

- **入力テキストボックス**

インデックス番号を指定して、公開するPSDファイルを指定できます。例：

  ```
  0, 2-3
  ```

- **公開ボタン**

アラートが表示されます。

{{<img src="./img/2025-07-18-16-13-19.png" width="400" class="popup-image">}}

Export Settings ダイアログが開きます。「Export」をクリックしてください。

{{<img src="./img/2025-07-18-16-14-01.png" width="400" class="popup-image">}}

  - **参照ボタン**

    Make sure the target book folder for the output matches your `App/{book}` directory.

> 最後に使用した出力フォルダが `kwikconfig.json` に保存されている場合があります。

    ```json
    {
      "name": "book free",
      "output": "../../../Solar2D/App/bookFree",
      "pages": [
        {"psd": "page01.psd", "name": "page01"},
        {"psd": "page02.psd", "name": "page02"}
      ]
    }
    ```

- Kwikは、画像とソースコードを出力フォルダに書き出します。画像は`assets`フォルダに、Luaファイルは`components`および`commands`フォルダに格納されます。

> TODO: SimpleBookのサンプルを使用して、`dist`を`src`に変更してください。

{{<img src="./img/2024-04-10-19-09-14.png" width="300" class="popup-image">}}

### アクティブなドキュメント

現在開いているPhotoshopドキュメントの画像とコードのみを公開できます。

{{<img src="./img/2025-07-18-16-16-53.png" width="400" class="popup-image">}}

  - **名前と不透明度の検証**

    Checks for layers that are completely transparent (which can cause export to fail) and ensures layer names only contain letters, numbers, and underscores.

  - **コードをエクスポート** - **画像をエクスポート** - **シーンをスキップ**

    If checked, the scene (page) index tables will not be updated. By default (unchecked), the scenes index is created from the list of PSD files in the Photoshop Files list. Check this if you don't want to update the scenes index.

### レイヤーグループ

> TODO: `Kwik4_1280x1920` を `page1` に変更してください。

レイヤーグループ内の各レイヤーごとに画像をエクスポートできます。

> デフォルトでは、レイヤーグループは単一の結合された画像として公開されます。レイヤーを個別にエクスポートするには、レイヤーグループを選択して「Unmerge」機能を使用する必要があります。

「Unmerge」ボタンを使用する前に、出力先フォルダを選択してください。フォルダは `App` フォルダ以下である必要があります。

{{<img src="./img/2025-07-18-16-19-23.png" width="400" class="popup-image">}}

結合を解除したいレイヤーグループを選択し、**Unmerge**ボタンをクリックしてください。

{{<img src="./img/2022-07-25-13-13-44.png" width="300" class="popup-image">}}

レイヤーグループの結合解除を取り消すには、リストから対象の項目を選択して**Cancel**ボタンをクリックしてください。リストから削除されます。

{{<img src="./img/2024-11-30-12-09-37.png" width="400" class="popup-image">}}

公開時には、マージされていないグループ内の各レイヤーのソースファイルと画像がエクスポートされます。

{{<img src="./img/2022-07-25-13-19-38.png" width="300" class="popup-image">}}

> TODO: `index.lua` において、マージされていないグループが正しい位置でインデックスされないバグを修正する。

  ```lua
  local scene = require('controller.scene').new(sceneName, {
      name = "kwik4_1280x1920",
      layers = {
            {  bg={} },
            {  copyright={} },
            {  star={} },
            {  hello={} },
            {  mycircle={} },
            {  myrect={},
            {  GroupA={
                  { SubA = {} },} },
      },
  ```

----
## 設定

プロジェクトのルートフォルダは、Settingsタブで設定できます。

{{<img src="./img/2025-07-18-16-31-00.png" width="400" class="popup-image">}}

- **フォルダを選択**
- **フォルダを表示**
- **新しいブック**

### 新規プロジェクト

 - {project name}
 - {book name}
 - **作成**

    This scaffolds the files and folders for a new Solar2D template project.

    {{<img src="./img/2024-04-30-20-35-55.png" width="400" class="popup-image">}}
 - {project name}
 - {book name}
 - 作成

    it scaffolds the files and folders of Solar2D template-project

    {{<img src="./img/2024-04-30-20-35-55.png" width="400" class="popup-image">}}

----

## ヒント

> [!TIP]「Active Document」で**Export images**を実行する際、Shiftキーを押しながら操作すると、選択されている単一のレイヤーのみをエクスポートできます。

> [!TIP]ハイフン「-」から始まるレイヤー名は、コードや画像の書き出し時に無視されます。

### 履歴

履歴パネルには、最近使用したPhotoshopのフォルダが表示されます。

ダブルクリックすると変更できます。Photoshopファイルのリストはメインパネル内で更新されます。

{{<img src="./img/2025-07-18-16-56-08.png" width="600" class="popup-image">}}
---
title: Eagle API
weight: 101
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 712695505323115a
translated_at: "2026-12-16"
---

> Eagle API

{{<img src="./img/2024-10-30-13-19-02.png" width="1080" class="popup-image">}}

Eagle APIを使用して、Eagleライブラリからフォルダへファイルをエクスポートするには、以下の手順に従ってください。

1. まず、Eagleライブラリからエクスポートしたいファイルを取得する必要があります。
2. 次に、APIを使用してファイルのパスやその他の必要な情報を取得します。
3. 最後に、Node.jsのファイルシステム操作を使用して、ファイルを任意のフォルダにコピーします。

具体的な手順の詳細は以下の通りです：

## ファイルを読み込み中

`eagle.item.getSelected()` メソッドを使用して、Eagleライブラリ内で現在選択されているアイテムを取得します[1]。このメソッドは、選択されたアイテムの配列を返します。

## ファイル情報の取得

アイテムを選択すると、ファイルパスを含むプロパティにアクセスできます。アイテムオブジェクトの `src` プロパティにファイルパスが格納されています[1]。

## ファイルの書き出し

ファイルをエクスポートするには、Node.jsの `fs` (file system) モジュールを使用して、元の場所から目的のフォルダへファイルをコピーする必要があります。

このプロセスを示すコードスニペットは以下の通りです：

```javascript
const fs = require('fs');
const path = require('path');

// Get the selected item
eagle.item.getSelected().then(items => {
  if (items.length > 0) {
    const item = items[0];
    const sourcePath = item.src;
    const fileName = path.basename(sourcePath);
    const destinationPath = '/path/to/your/folder/' + fileName;

    // Copy the file
    fs.copyFile(sourcePath, destinationPath, (err) => {
      if (err) {
        console.error('Error exporting file:', err);
      } else {
        console.log('File exported successfully');
      }
    });
  } else {
    console.log('No item selected');
  }
}).catch(err => {
  console.error('Error getting selected item:', err);
});
```

このコードでは：

1. 選択されたアイテムを取得するには `eagle.item.getSelected()` を使用します。
2. ソースパス (`item.src`) とファイル名を抽出します。
3. ファイルの書き出し先となるパスを構築します。
4. `fs.copyFile()`を使用して、ファイルをソースからデスティネーションへコピーします。

'/path/to/your/folder/' を、ファイルをエクスポートしたい実際のパスに置き換えてください。

この手法では、Eagle Plugin APIとNode.jsのファイルシステム操作を使用することで、Eagleライブラリからシステム上の任意のフォルダへファイルをエクスポートできます[1]。

引用: [1] https://developer.eagle.cool/plugin-api
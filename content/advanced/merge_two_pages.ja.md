---
title: "2つのページを結合"
chapter: true
weight: 13
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 8e577c9925b3a35d
translated_at: "2026-12-16"
---

- [ ] TBI マージページツール

既存の2つのページから新しいページを作成するためのコピーツールです。

2つのページからインデックステーブルを読み取ることでマージが行われます。

- components/page1/index.lua
- components/page2/index.lua

次に、ユーザーがツール内でマージするレイヤー、イベント、オーディオ、グループを選択します。

このツールは、新しい index.lua を含む新しいページを作成するために、command(mac) または .bat(win) のコピーを作成します。アセットフォルダ内のすべてのファイルと画像は、そのページの新しいフォルダへとコピーされます。

> 2つのindex.luaを手動で1つに統合することも可能です。

> components/pageNew/layres にコピーした page1 と page2 の Lua ファイルが、assets/images/page1, page2/*.png を参照しています。



## コレクションサンプル

- controller/sceneCollection.lua
- controller/bookCollection.lua

  ```lua
  require("controller.bookCollection").new{ books = {
    {name="book", image="landscape.png"},
    {name="keyboard", image="page1.png"},
    {name="kwikTheCat", image="page1.png"},
    {name="lingualSample", image="page1.png"},
    }
  }
  local composer = require("composer")
  composer.gotoScene("bookCollection")
  ```
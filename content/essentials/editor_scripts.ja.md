---
title: (TODO)エディタースクリプト
weight: 150
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 78d98b260f4e1744
translated_at: "2026-12-16"
---

## Solar2Dを起動 → `kwik run --editor`

Kwik editorで編集する際、ズームしたい場合はデフォルトのスケールを1または2に変更できます。その場合は、Solar2D simulatorでKwik Editor Landscape 2x skinを使用してください。なお、simulatorではKwik editing用に1180x1920を使用します。

[get_started/step2_editor/#simulator-skin](get_started/step2_editor/#simulator-skin)

macOS
```
kwik run --editor --scale 2x --singleton
```

Windows
```
kwik run --editor --scale 2x --singleton
```

```lua
if env.mode == "development" or env.mode == "debug" then
  env.props = {
    name = env.book,
    editor = true,
    gotoPage = env.goPage,
    language = "", -- empty string "" is for a single language project
    position = {x = 0, y = 0},
    gotoLastBook = true,
    unitTest = false,
    httpServer = false,
    scale      = 1,
    showPageName = true,
    turnOffNativeVideo = true
  }
```

skin2x

{{<img src="./img/2026-01-14-13-14-31.png" width="1200" class="popup-image">}}

---

## モードの切り替え

使用量は`kwik run --mode debug|dev|prod`で、`main.lua`の`env.mode`と`config.lua`の`scale`の値が同時に切り替わります：

-   debug
    mode="debug"
    scale="adaptive"
- dev
    mode="development"
    scale="adaptive"

- prod
    mode="production"
    scale="letterbox"

```bash
kwik run --mode prod     # production + letterbox
kwik run --mode dev --editor   # development + adaptive, in the editor
```

リジェクト（`main.lua` または `config.lua`：フラグによるパッチ適用が不可能な場合は exit 3 となります）の詳細、およびペアが一緒に書き込まれる理由、あるいは全く書き込まれない理由については、[Running a project > `--mode`]({{% relref "/kwik_CLI/run#--mode" %}}) を参照してください。

---

## create_book → `kwik book new`

使用方法: `kwik book new [book] [pages…]`

```bash
kwik book new MyStory
kwik book new MyStory page1 page2 page3
```

従来の `create_book.command` (Mac) / `create_book.bat` (Win) では、まず `destination` (`Solar2D`) が必要でした。`kwik` はプロジェクト上で動作するため、出力先の引数は不要です。`create_book_class.command` は `kwik page add <book> <page> --layer <file> --class <name>` です。

[Books and pages]({{% relref "/kwik_CLI/book_page" %}}) — 動詞の全リストと生成されるもの

[introduction/kwik_editor → 手動で新規プロジェクトを作成する]({{% relref "/introduction/kwik_editor#new-project-manually" %}})

---

## フォント

このページで以前使用されていた Google-fonts スクリプトは廃止されており、URL が 404 エラーになります。現在は CLI を使用してフォントをインストールしてください：[Fonts > `kwik font` でフォントを取得する]({{% relref "/essentials/font" %}}#fetching-fonts-with-kwik-font)

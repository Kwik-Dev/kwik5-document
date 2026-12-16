---
title: "SyncText"
weight: 40
summary: "SyncTextアセット：ナレーション付きのmp3ファイル、テキストの書き起こしファイル、そして音声に合わせてページ上の単語をハイライトできる単語レベルのフォルダで構成されています。"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: c77e0a1c5282f1b7
translated_at: "2026-12-16"
---

SyncTextアセットは、`App/<Book>/assets/audios/sync/`形式のナレーションとその書き起こしテキストで構成されます。アセットビューには、これらがペアとして表示されます。

<img src="{{< ref-img "./img/sync-list.png" >}}" width="400" class="popup-image">

言語ごとに1つのフォルダを作成し、単語のタイミングについては1行につき1つのフォルダを作成してください。

```
assets/audios/sync/
  alphabet.mp3            alphabet.txt
  en/
    i_am_a_cat.mp3        i_am_a_cat.txt
    i_am_a_cat/
      i.mp3  am.mp3  cat.mp3
  jp/
    i_am_a_cat.mp3        i_am_a_cat.txt
    i_am_a_cat/
      i.mp3  am.mp3  cat.mp3
```

`.txt`は、フォルダ内に単語ごとのファイルが格納された形式になっています。これにより、文章の再生に合わせて単語をハイライトさせることが可能になります。

## propsファイル

標準的な[audio](audio.md)コンポーネント — `App/<Book>/components/<page>/audios/sync/<Name>.lua` — と同じ場所と形状で、以下の機能を利用できます： `type = "sync"`

```lua
local Props = {
  name      = "i_am_a_cat",
  type      = "sync",
  language  = {"en", "jp"},
  wordclick = true,
  autoPlay  = true,
  channel   = 2,
}
return Props
```

`wordclick`を使用すると、単語を単独でタップ可能にできます。`language`を使用すると、アセットをそのページで宣言されている言語のみに制限できます。

## 宣言

```lua
-- App/<Book>/<page>.lua
components = {
  layers = {
    { bg       = {} },
    { iamacat  = { class = { "sync" } } },
  },
  audios = {
    long = { "GentleRain" },
    sync = { "alphabet", "i_am_a_cat", "my_name_is_kwik" },
  },
},
language = {"en", "jp"},
```

レイヤーには `sync` クラスが含まれ、サウンドは独自の `sync` グループ内で宣言されます。また、ページにはアセットの `language` プロパティで使用されているものと同じキーを用いて、言語が宣言されます。

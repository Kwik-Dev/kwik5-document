---
title: "SyncText"
weight: 40
summary: "SyncText assets: a narrated mp3 paired with a txt transcription, and the word-level folders that let a page highlight a word as it is spoken."
---

A SyncText asset is a narration and its transcription, both in `App/<Book>/assets/audios/sync/`.
The Asset View lists the pair together:

<img src="{{< ref-img "./img/sync-list.png" >}}" width="400" class="popup-image">

One folder per language, one folder per line for the word timings:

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

The `.txt` is the same text split into the words the folder holds one file each for; that is what
lets a word be highlighted while the sentence plays.

## The props file

Same place and shape as a plain [audio](audio.md) component —
`App/<Book>/components/<page>/audios/sync/<Name>.lua` — with `type = "sync"`:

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

`wordclick` makes a word tappable on its own; `language` limits the asset to the languages the page
declares.

## Declaring it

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

The layer carries the `sync` class, the sounds are declared in their own `sync` group, and the page
declares the languages — the same keys the asset's `language` property uses.

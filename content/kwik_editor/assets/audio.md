---
title: "Audio"
weight: 10
summary: "Audio assets: the audios folder, the props file the editor generates per sound, and how a page declares which sounds it uses."
---

Sound files go under `App/<Book>/assets/audios/`. Sub-folders are ordinary — a project usually
keeps short effects and long beds apart, and the Asset View shows the folder as part of the name:

<img src="{{< ref-img "./img/audio-list.png" >}}" width="400" class="popup-image">

`short/Crickets.wav` is `audios/short/Crickets.wav` on disk.

## Declaring the sounds of a page

A page names the sounds it uses in its scene file, `App/<Book>/<page>.lua`, grouped by the same
folder names:

```lua
components = {
  layers = { },
  audios = {
    long  = { "GentleRain", "Tranquility" },
    short = { },
  },
  groups = {}, timers = {}, variables = {}, page = { }
},
```

## The props file

Each sound gets a small component file the editor writes for it, at the path its folder implies:

```
App/<Book>/components/<page>/audios/<folder>/<Name>.lua
```

```lua
local name = ...

local props = {
  name     = "GentleRain",
  type     = "stream",
  autoPlay = false,
  channel  = 1,
  folder   = nil,
  filename = "GentleRain.mp3",
}

local M = {
  -- name        = {{aname}},
  -- type        = {{atype}},
  -- language    = nil  -- or {"en", "jp"},
  -- filename    = "{{fileName}}",
  -- folder      = nil
  -- allowRepeat = false,
  -- autoPlay    = {{aplay}},
  -- deplay      = {{adelay}},
  -- volume      = {{avol}},
  -- channel     = {{achannel}}
  -- loops       = {{aloop}},
  -- fadein      = {{tofade}},
  -- retain      = {{akeep}}
}
-- you can play it with UI.audios[self.name]:play()

return require("components.kwik.page_audio").set(props)
```

The commented block is the reference set of properties; the live ones at the top are what the
editor writes when you set them in the panel. `folder` is set when the file sits in a sub-folder,
and `type` is `"stream"` for a plain sound or `"sync"` for a narrated one (see [SyncText](sync.md)).

At runtime the module registers the sound on `UI.audios`, which is what the
[audio action commands](../actions/Audio/_index.md) address with their `target` parameter.

## Linking

`kwik asset link <asset> <layer> --class audio --book <book>` writes the same props file and the
`model.lua` entry from the terminal; `kwik asset check --book <book>` reports a sound that a page
declares but nothing on disk backs.

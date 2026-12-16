---
title: "Asset View"
chapter: true
weight: 80
summary: "Asset View: the media library under App/<book>/assets, its five tables, and the model.lua that links an asset to a layer."
---

A book's media lives in one place, `Solar2D/App/<Book>/assets/`, and the editor's **Asset View**
lists what is there. Add files with Finder or File Explorer — the editor never copies media into
the project, it reads the folders.

The folder names are fixed. The controller hands the runtime one directory per kind
(`kwik/controller/index.lua`):

| kind | directory |
|---|---|
| audios | `App/<Book>/assets/audios/` |
| images | `App/<Book>/assets/images/` |
| sprites | `App/<Book>/assets/sprites/` |
| thumbnails | `App/<Book>/assets/thumbnails/` |
| videos | `App/<Book>/assets/videos/` |
| particles | `App/<Book>/assets/particles/` |
| www | `App/<Book>/assets/www/` |

The editor scans `App/<Book>/assets/` folder by folder (`kwik/editor/asset/assetHelper.lua`,
`scanAssetFolders`), and a folder it does not know is not a table. Sub-folders *are* allowed, and
show as `folder/name` in the list.

<img src="{{< ref-img "./img/asset-folders.png" >}}" width="400" class="popup-image">

## The five tables

Click the asset icon in the top bar

<img src="{{< ref-img "./img/icons/toolAssets.png" >}}" width="48" class="popup-image">

and the panel offers one tab per asset kind (`kwik/editor/asset/model.lua`):

<img src="{{< ref-img "./img/asset-tabs.png" >}}" width="400" class="popup-image">

| tab | folder | what a row is |
|---|---|---|
| [Audio](audio.md) | `audios/` | a sound file — `.mp3`, `.wav`, … |
| [Particles](particles.md) | `particles/` | a particle texture (`.png`) |
| [Sprites](spritesheet.md) | `sprites/` | an image sheet `.png` **and** the `.lua` of the same name that describes its frames |
| [SyncText](sync.md) | `audios/sync/` | a `.mp3` and its `.txt` transcription |
| [Video](video.md) | `videos/` | a video file |

Two of these are *not* drawn on a layer, and the difference decides what has to exist before the
asset does anything:

- **Audio** is played by an [action](../actions/_index.md) — a command such as `audio.play` bound to
  a button, a page load or a timer (or the asset's own `autoPlay`).
- **Particles, Sprites, SyncText and Video** are [layer replacements](../components/replacement/_index.md):
  a class on a layer that swaps the layer's image for the media, keeping its position and size.

## assets/model.lua

The library has a data file of its own, `Solar2D/App/<Book>/assets/model.lua`. It is what links an
asset to the components that use it, and it has two kinds of section (`kwik5-CLI`,
`lua/lib/asset.lua`):

| kind | sections | meaning |
|---|---|---|
| linkable | `audios`, `syncs`, `videos`, `particles`, `sprites`, `www` | assets a class references; each entry carries `links = {}` |
| registry | `images`, `fonts`, `thumbnails` | plain file lists the editor fills by scanning |

```lua
local M = {
  audios = {}, sprites = {},
  videos = {}
}
return M
```

The editor and the CLI share that file, so the same operations are available from a terminal:

```
kwik asset list   [<book>] [<folder>]      # the filesystem scan, as the Asset View sees it
kwik asset show   [<book>] [<folder>]      # model.lua plus the asset each class names
kwik asset check  [<book>]                 # bad-entry / broken / dangling / duplicate / stale / unlinked
kwik asset sync   [<book>] [--prune]       # rescan the folders into the registry sections
kwik asset link   <asset> <layer> --class <c> --book <b> [--pages …]
kwik asset unlink <asset> <layer> --class <c> --book <b> [--pages …]
```

`check` is the one to run after moving files around by hand: a `dangling` entry means `model.lua`
names a file that is gone, an `unlinked` one means a file nothing references.

## What a link looks like

Linking an asset to a layer is what turns a file into a component: the class on the layer points at
the asset by name. The per-kind pages below show the exact property in each case —
[`audio`](audio.md) for the audio props file, [`sprite`](spritesheet.md) for the image sheet, and so
on. The essentials chapter has the walkthrough end to end:
[Component & Asset](../../essentials/component_with_asset.md).

---
title: Video and animation playback
weight: 110
summary: "The seven ways Kwik can play a movie or an animation — native video, full-screen media, web view, Ogg Theora, spritesheets, PNG sequences, WebP — and the sample page in kwik5-sample-books / biscuit-comes-home that demonstrates each one."
---

## Video

There are seven patterns for playing a movie or an animation file. Everything except the
web view and Media Play is a **Kwik layer class** you attach to a layer in the editor;
Media Play and the web view are driven by External Code or the `web` class.

| Method | Kwik class | Remote URL | Local file | Format | Notes |
|---|---|---|---|---|---|
| Native play | `video` | ✅ | ✅ | MP4, MOV | `native.newVideo`; MOV can carry a transparent background on iOS |
| Media play | — (External Code) | ✅ | ✅ | MP4, MOV | `media.playVideo`, full screen, system controls |
| Web view | `web` | ✅ | ✅ | any browser-supported format | `native.newWebView`, so YouTube and other streaming services work |
| Plugin movie | `ogv` (custom class in the samples) | ❌ | ✅ | OGV / OGG (Theora) | `plugin.movie`; custom filters can be applied |
| Spritesheet | `sprite` | ❌ | ✅ | PNG (+ `.lua` / `.json` frames) | TexturePacker, Adobe Animate, or uniform tiles |
| Sequential PNG | `video_png` | ❌ | ✅ | numbered PNGs | one file per frame, no codec |
| Plugin extended image | — (plugin_gfxe) | ❌ | ✅ | WebP (also QOI, SVG) | animation is WebP-only |

## Where each method lives in the samples

| Method | Sample project / book / page |
|---|---|
| Native play | `kwik5-sample-books` → `replacement/video` (two players) and `biscuit-comes-home` → `biscuit_design/video` (play/pause/resume/mute) |
| Media play | no sample page — External Code only (snippet below) |
| Web view | `kwik5-sample-books` → `replacement/web` |
| Plugin movie (OGV) | `biscuit-comes-home` → `biscuit-video` (one scene per page turn) |
| Spritesheet, uniform | `biscuit-comes-home` → `biscuit_design/sprite` |
| Spritesheet, TexturePacker | `biscuit-comes-home` → `biscuit_design/sprite_texturepacker` |
| Spritesheet, Adobe Animate | `biscuit-comes-home` → `biscuit_design/sprite_animate` |
| Sequential PNG | `biscuit-comes-home` → `biscuit_design/video_png` |
| WebP / QOI / SVG | no sample page in either project; see `Kwik-Dev/Solar2D-Graphics-Extensions` |
| Action on video end | no sample page; `actions.onComplete` on the `video` class (below) |

## Running the samples

**`kwik5-sample-books`** is content, not a `kwik` project: open its `Solar2D/main.lua` in
the Simulator, after pointing `env.book` / `env.page` at the book and page you want.

```bash
"/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator" \
  -no-console YES "$PWD/Solar2D/main.lua"
```

**`biscuit-comes-home`** is a full `kwik` project; edit `env.book` / `env.page` in
`Solar2D/main.lua`, then `kwik run .`. The books used here:

- `biscuit_design` — one page per design sample: `video`, `video_png`, `sprite`,
  `sprite_texturepacker`, `sprite_animate`, `sync`, `audio`, …
- `biscuit-video` — the Ogg Theora book, one scene per page turn.

## Native play — `video`

`native.newVideo` inside the page, driven by the `video` layer class. It is the only
method that keeps the movie inside the page layout, so UI can sit over or beside it.

**`biscuit_design/video`** — a `screen` layer with `class = { "video" }` and
`url = "videos/design_slate.mp4"`, `isLocal = true`, plus four button layers wired to the
page's `go_vplay` / `go_vpause` / `go_vresume` / `go_vmute` actionCommands — the first three
call `AC.Video:play` / `:pause` / `:play`; `go_vmute`'s rendered module is empty in this
project (re-render it from a current plugin for the mute button). The clip has a burnt-in
timecode, so pause/resume/loop are visible on the frame itself.

{{<img src="./img/video-native.png" width="600" class="popup-image">}}

**`replacement/video`** (kwik5-sample-books) is the bare version: two layers (`rect_0`,
`ellipse_0`) both with `class = { "video" }`, `isLocal = true`,
`url = "videos/kwikplanet.mp4"`, `loop` and `rewind` set — no buttons, the class plays on
its own.

Layer options the class reads: `url`, `isLocal`, `autoPlay`, `loop`, `rewind`, `target`.
A remote file uses `isLocal = false` and a URL; a local one is relative to
`App/<book>/assets/`, so `"videos/kwikplanet.mp4"` means
`App/<book>/assets/videos/kwikplanet.mp4`.

> In editor mode, `env.props.turnOffNativeVideo = true` (the project template's default)
> makes the class **print a notice and draw nothing** — native video is a platform view and
> sits above the editor UI. `biscuit-comes-home` sets it to `false` for this very page; set
> it to `false` too when you want to see the video while laying the page out.

## Media play — full screen

There is **no sample page** for this method in either project: it is not a layer class.
Use a button with **External Code**:

```lua
local onComplete = function( event )
   print( "video session ended" )
end

local showControls = true

-- remote
media.playVideo(
    "https://example.com/kwikplanet.mp4",
    media.RemoteSource, showControls, onComplete )

-- or a file bundled in App/<book>/assets/videos/
media.playVideo( "videos/kwikplanet.mp4", showControls, onComplete )
```

The player is full screen with system controls; nothing else on the page is visible while
it runs.

## Web view — `web`

`native.newWebView` in a layer. Use it for a page of HTML, and for streaming services
(YouTube, Vimeo) that the other methods cannot play.

**`replacement/web`** (kwik5-sample-books) — `rect_0` with `class = { "web" }` and
`url = "index.html"`; the page has no commands. The HTML is copied into the app and shown
in the layer's rectangle:

{{<img src="./img/video-web.png" width="600" class="popup-image">}}

For a streaming URL, point `url` at an HTML page that embeds the player (the pattern the
old `youtube.html` used), or open the browser instead with a button's **Web ▸ Go to URL**
interaction.

## Plugin movie — OGG / Theora

Kwik uses the fork **https://github.com/Kwik-Dev/plugin_movie** (upstream:
`ANSH3LL/plugin_movie`). Why the fork, how to install it, and the size check:
[Plugins and build.settings]({{% relref "/introduction/plugins" %}}#pluginmovie-the-ogg-theora-video-plugin).

**`biscuit-comes-home` → `biscuit-video`** is the sample: one scene per page turn, each with
a background layer and a `<page>_video` layer whose class is the project's own
`custom/components/ogv.lua` (a thin wrapper around `plugin.movie`). The movie draws itself
into the page and its own transport controls (rewind, pause, stop, loop) sit under it:

{{<img src="./img/video-ogv.png" width="600" class="popup-image">}}

Notes from that project:

- `plugin.movie` is a native plugin: `build.settings` must declare it, and the Simulator
  warns `plugin.movie is not configured in build.settings` when the project has not;
- it wants a **resource-relative** filename (`assets/videos/<page>.ogv`), not an absolute
  path;
- OGV only — convert with ffmpeg first:

```bash
ffmpeg -i video.mp4 -c:v libtheora -q:v 7 -c:a libvorbis -q:a 5 -pix_fmt yuv420p video.ogv
```

## Spritesheets — `sprite`

One PNG plus a frame description: uniform tiles, a TexturePacker `.lua`, or an Adobe
Animate `.json`. `biscuit_design` has all three side by side, same artwork, same buttons
(`views`, `pairs`, `pause`, `play`).

**`biscuit_design/sprite_texturepacker`** — frames read from
`assets/sprites/ellie_views.lua` and the shared `ellie_views.png`:

{{<img src="./img/video-sprite-texturepacker.png" width="600" class="popup-image">}}

**`biscuit_design/sprite_animate`** — the same PNG through the Animate loader
(`ellie_views.json`, `spriteSourceSize` offsets):

{{<img src="./img/video-sprite-animate.png" width="600" class="popup-image">}}

**`biscuit_design/sprite`** is the uniform-tile variant; `kwik5-sample-books` also has
`replacement/sprite` and `asset/sprite`.

The class's own caption is worth repeating: on this path the frames are drawn as images —
`display.newSprite` does not surface the frames it renders, which is why the sample uses one
image object per frame.

## Sequential PNG — `video_png`

A folder of numbered PNGs, no codec, no audio. **`biscuit_design/video_png`** — `screen`
layer with `class = { "video_png" }`, `url = "videos/design_seq"`, frames
`img0001.png … img0024.png` (the class's `prefix = "img"`); the page autoplays it (the class has no command surface, so there is
nothing to wire):

{{<img src="./img/video-video-png.png" width="600" class="popup-image">}}

## WebP, QOI and SVG — plugin_gfxe

No sample page exists in these two projects. The plugin renders QOI, SVG and animated WebP;
see [Solar2D Graphics Extensions](https://github.com/Kwik-Dev/Solar2D-Graphics-Extensions)
(upstream: `ANSH3LL/Graphics-Extensions-for-Solar2D`):

| Format | Description | Animated |
|---|---|---|
| SVG | XML vector image | ❌ |
| SVGZ | gzipped SVG | ❌ |
| WebP | lossy/lossless image, like GIF with alpha | ✅ |
| QOI | "Quite OK Image", fast lossless | ❌ |

## Triggering an action when a video ends

No sample page ships for this, but the `video` class supports it: when the movie's `ended`
phase fires **and** the layer has `loop` or `rewind` set, the class dispatches the scene
event named by `actions.onComplete`. Add that entry to the layer's class file, then create
the actionCommand it names (show/hide a layer, play an animation, toggle the navigation
strip):

```lua
local M = {
  properties = { target = "videoFrame", isLocal = true, url = "videos/kwikplanet.mp4",
                 loop = false, rewind = true },
  actions = { onComplete = "videoFinished" },
  layerProps = layerProps,
}
```

Two gotchas measured in this project:

- the generated class template still spells the field `onCompelete` while the runtime reads
  `onComplete` — set it by hand (or fix the class file) until the template is corrected;
- the listener is only installed when `loop` or `rewind` is truthy, so a "play once, then act"
  video needs `rewind = true` (the runtime rewinds it for you).

---

## Reference — plain Solar2D

The API underneath the classes, for code outside a page:

```lua
-- Native video in a rectangle
video = native.newVideo( videoFrame.x, videoFrame.y, videoFrame.width, videoFrame.height )
video:load( "https://coronalabs.com/video/bbb/BigBuckBunny_640x360.m4v", media.RemoteSource )
video:addEventListener( "video", videoListener )

-- Full-screen player
media.playVideo( "https://coronalabs.com/video/bbb/BigBuckBunny_640x360.m4v",
                 media.RemoteSource, true )

-- Spritesheet: TexturePacker frames
local umaSheet = graphics.newImageSheet( "uma.png", options )
local sprite   = display.newSprite( sceneContainer, umaSheet,
                                    { name = "uma", start = 1, count = 8, time = 1000 } )

-- Spritesheet: uniform tiles
local characterSheet = graphics.newImageSheet( "sprites.png", {
  width = 50, height = 50, numFrames = 64,
  sheetContentWidth = 800, sheetContentHeight = 200,
} )
```

### Plugin movie API

```lua
-- returns a texture object
movie.newMovieTexture{
    filename = string, -- the video's filename [required]
    baseDir  = userdata, -- e.g. system.ResourceDirectory [optional]
    channel  = number,   -- audio channel [optional]
}

-- returns an imagerect
movie.newMovieRect{
    x = number, y = number,          -- [required]
    width = number, height = number, -- [required]
    filename = string,               -- [required]
    baseDir  = userdata,
    channel  = number,
    listener = function,             -- receives this object's events
}

-- returns a group with two imagerect objects; the channels must differ
movie.newMovieLoop{
    x = number, y = number,
    width = number, height = number,
    channel1 = number, channel2 = number,
    filename = string,
    baseDir  = userdata,
    listener = function,
}
```

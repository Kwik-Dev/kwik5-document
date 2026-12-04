---
title: "Plugins and build.settings"
weight: 7
---

`Solar2D/build.settings` is the project's Solar2D settings file. `kwik new` copies it from
`kwik5-project-template`, and it is a normal tracked file — edit it in your project, not in the
template.

Two blocks in it matter day to day: `settings.plugins` (native plugins to load) and
`settings.excludeFiles` (what must not be packaged). This page covers the plugins the template
ships, what each is for, and the one plugin you install by hand.

## Declaring a plugin

```lua
settings = {
    plugins = {
        ["plugin.zip"] = {
            publisherId = "com.coronalabs",
        },
    },
}
```

The key is the module name you `require`, and `publisherId` is who publishes it. For the
**Simulator**, Solar2D resolves a declared plugin through its own catalog
(`~/Library/Application Support/Corona/Simulator/Plugins/`), downloading it once if it is not
there. For a **device build** (Android, iOS, macOS) a third-party plugin also needs a URL per
platform, because the builder cannot reach the marketplace:

```lua
["plugin.movie"] = {
    publisherId = "com.ansh3ll",
    supportedPlatforms = {
        android = { url = "https://…/plugin.movie.tgz" },
        iphone  = { url = "https://…/plugin.movie.tgz" },
    },
},
```

A plugin that is **not** declared cannot be required. If a Lua chunk does `require("plugin.x")` and
`plugin.x` is missing from `build.settings`, the require fails — and because most Kwik components
guard with `pcall`, the failure is usually quiet. `plugin.movie` below is the worked example: the
symptom was a video book that had lost its playback controls.

## The plugins the template declares

| plugin | publisher | what it does | who uses it |
| --- | --- | --- | --- |
| **`plugin.zip`** | `com.coronalabs` | zip/unzip archives | the Kwik plugin: `bookstore/controller/downloadManager.lua` and `installer/download.lua` — book and store downloads are archives |
| **`plugin.tinyfiledialogs`** | `com.xibalbastudios` | native open/save dialogs | the Kwik editor: `editor/controller/selector/selectApp.lua`, `editor/parts/basePropsControl.lua` — picking a PSD, a folder, an asset |
| **`plugin.nanosvg`** | `com.coronalabs` | renders SVG | `lua_modules/materialui/mui-svg.lua` — the material UI icon set |

Also present but **commented out** in the template, so nothing loads them until you ask:

| block | why it is a comment |
| --- | --- |
| `plugin.kwik` (`com.kwiksher`) | the Kwik runtime is Lua in `Solar2D/lua_modules/kwiksher/`, installed by `kwik install` — not a native plugin. The block is a leftover placeholder |
| `plugin.google.iap.billing.v2`, `plugin.amazon.iap` | in-app purchase, for a book that sells inside the app. Needs the billing permission in `settings.android.usesPermissions` too |
| `plugin.mouseHover` (`sg.btn`) | hover events, for a desktop or web build |

If a plugin you add is not used by every book in the project, declare it anyway and remove the
`require` — the declaration costs nothing at runtime.

## `plugin.movie`: the Ogg Theora video plugin

This one is not from the marketplace. **Kwik uses the Kwik-Dev fork:
[`Kwik-Dev/plugin_movie`](https://github.com/Kwik-Dev/plugin_movie)** (branch `feature/macos-ios`),
not upstream `ANSH3LL/plugin_movie`.

| | |
| --- | --- |
| what it does | decodes an `.ogv` (Ogg Theora) file into a **texture**, so a clip can be a display object — composited, chroma-keyed, moved and scaled like an image, instead of a video player floating above the scene |
| who uses it | the `ogv` custom class in a book (`Solar2D/custom/components/ogv.lua`), through `require("plugin.movie")`. The rest of Kwik does not need it |
| why the fork | the marketplace build (2022) **frees the decoder on `stop()`**, so `stop()` + `play()` — what the transport bar's stop and restart buttons do — crashes the app. The fork's `1b506d1 fix(macos): stop() rewinds in place instead of freeing the decoder` is the difference |

### Install it by hand (Simulator)

It is deliberately **not** declared in `build.settings`: declaring it makes the Simulator install
its own 2022 marketplace build over yours, which brings the crash back.

```bash
cp ~/GitHub/plugin_movie/dist/mac/plugin_movie.dylib \
   "$HOME/Library/Application Support/Corona/Simulator/Plugins/"
stat -f '%z %Sm' "$HOME/Library/Application Support/Corona/Simulator/Plugins/plugin_movie.dylib"
```

The size is the whole check:

| size | date | what it is |
| --- | --- | --- |
| **822432** | 2026-11-25 | **the fixed fork build — this is the one you want** |
| 901136 | 2022-05-08 | the marketplace build; `stop()` frees the decoder |
| 770584 | 2026-11-25 | an older local build that this Simulator does not load at all |

Build it yourself if `dist/` is stale:

```bash
cd ~/GitHub/plugin_movie && git switch feature/macos-ios && ./mac/build.sh "$PWD/build-out"
cp build-out/plugin_movie.dylib "$HOME/Library/Application Support/Corona/Simulator/Plugins/"
```

For a **device** build, the plugin has to be declared with a URL per platform, as in the example
above — the Simulator's `Plugins/` directory does not exist on a phone.

### What a missing plugin looks like

Silent, which is the reason for this section. The layer falls back to its **poster still**, and the
poster is the clip's first frame — so the page looks correct. The transport bar is built only after
a texture opens, so it is missing too, and *that* is the only visible symptom: a video page with no
buttons.

`ogv.lua` prints one line for it now, once per run:

```
[ogv] ERROR: plugin.movie is NOT loaded (require() failed) — every video layer shows its
poster with NO transport bar. …
```

Note the warning Solar2D prints in that same situation diagnoses nothing:

```
WARNING: plugin.movie is not configured in build.settings
```

It appears whether the plugin loads or not — including on a working setup with the declaration
commented. Do not chase it; check the dylib's size instead.

## Checking what is actually installed

```bash
ls -l ~/Library/Application\ Support/Corona/Simulator/Plugins/
```

`plugin_<name>.dylib` is the simulator binary, and `plugin.<name>/` (when present) holds that
plugin's support files. `catalog.json` next to them is the Simulator's own record of what it has
installed and when — it is what makes the Simulator re-download a plugin, so it is also why a
hand-copied binary survives until the next update.

## See also

- [Video]({{% relref "/essentials/video" %}}) — the three ways a Kwik book plays video, and how to
  encode a clip to `.ogv`
- [Solar2D Build For Device]({{% relref "/essentials/solar2d_build_for_device" %}}) — the rest of
  `build.settings` (orientation, splash, permissions, icons)
- Solar2D's own reference: [Project Build Settings](https://docs.coronalabs.com/guide/distribution/buildSettings/index.html),
  [Working with Plugins](https://docs.coronalabs.com/guide/programming/plugins/index.html)

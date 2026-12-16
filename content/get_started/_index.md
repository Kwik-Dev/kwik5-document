---
title: "Get Started"
chapter: true
weight: 2
---

- [x] Kwik plugin update
- [x] TODO: Download .ccx from Release instead of exporter_20241111-2115.zip
- [ ] Where to check the version number?

## Kwik Tools Overview

- **Kwik Exporter extension for Photoshop**
  
  1. Open the Kwik Exporter extension from: Plugin > Kwik Exporter
  2. Project Settings: {path to a kwik project}/kwik5-project-template
  3. Photoshop Files Open: {path to a kwik project}/Photoshop/book

  <img src="{{< ref-img "./img/2026-10-27-16-23-33.png" >}}" width="1600" class="popup-image">

- **Solar2D Simulator with Kwik Editor**

  1. Solar2D Open Project: {path to a kwik project}/Solar2D/main.lua
  2. Skin Open from Window > View As > Kwik Editor Landscape

  <img src="{{< ref-img "./img/2026-10-27-16-25-36.png" >}}" width="1600" class="popup-image">

```mermaid
graph TB

subgraph Solar2D

  subgraph App
    src[[source <br> Lua files]]
    subgraph Assets
      media[(media  <br>  .mp3 .wav  <br> .mp4 .mov )]
      images
    end
  end
  subgraph KwikEditor
     anim(animation tool)
     button(button tool)
     audio(audio tool)
     video(video tool)
     etc( phsics, timer, var ..)
  end
end

subgraph Photoshop
  PSD[[PSD files]]
  Kwik((extension <br>Kwik Exporter))
end

PSD -.-> Kwik
Kwik -.-> images
Kwik -.-> src
```

- [kwik5 project template](https://github.com/Kwik-Dev/kwik5-project-template/releases)

  You can scaffold a project template using the Kwik exporter. See [introduction/#step-2--using-the-kwik-exporter-in-photoshop](introduction/#step-2--using-the-kwik-exporter-in-photoshop)

  | Name | Description | Path | Note |
  |:------|:------|:------|:------|
  | psd files | Photoshop files in a folder | Photoshop/book/landscape.psd<br>Photoshop/book/portrait.psd | Open .psd files from the **Kwik Exporter extension panel** |
  | Solar2D project | Solar2D project for Kwik framework | Solar2D | Open main.lua in Solar2D folder with **Solar2D Simulator** |

- **Folder structure in the kwik5 project template:**

  <img src="{{< ref-img "./img/2026-11-29-16-18-14.png" >}}" width="300" class="popup-image">

-----

## Downloadables

The Photoshop plugin `com.kwiksher.kwik5.exporter_PS.ccx` is available in the release tab. Please download it:

- https://github.com/Kwik-Dev/kwik5-project-template/releases/latest/download/com.kwiksher.kwik5.exporter_PS.ccx

>[!TIP] For developers:
>Use the **`kwik` CLI** to set up `lua_modules/kwiksher/kwik` etc. — `kwik install <project>`
(or `kwik update <project>`). The old `update_kwik.sh` / `update_kwik.bat` scripts have been
>retired. See [Utilities]({{% relref "/kwik_CLI/utilities" %}}).

### Kwik5 Project Format

A typical Kwik project includes these files and folders:

```
Photoshop
  book
    landscape.psd
    portrait.psd
  icon
    desktop
    icon_splash_launch-assets
    icon_splash_launch.psd
Solar2D
  App/book
  main.lua
  build.settings
  config.lua
  ...
.kwik/
  project.json      # the manifest `kwik` reads and writes
```

- **build.settings**

  Portrait or landscape is set when the Kwik exporter scaffolds a project. See [introduction/#step-2--using-the-kwik-exporter-in-photoshop](introduction/#step-2--using-the-kwik-exporter-in-photoshop)

- **main.lua**

  Change `env.mode = "development"` to `"production"` for device builds.

  See [introduction/#mainlua]

- **config.lua**

  Change `adaptive` to `letterbox` for device builds.

  See [introduction/#configlua](introduction/#configlua)

- **Photoshop/book**

  `portrait.psd` and `landscape.psd` in Photoshop/book are explained in [Photoshop > PSD Screen Size Orientation]({{% ref "/Photoshop/screen_size_orientation/" %}} "PSD Screen Size Orientation")

- **Photoshop/icon**

  This folder contains sample PSDs and files for creating app icons for iOS, Android, macOS, and Win32. See [Essentials > App Icon Launch/Splash image]({{% ref "/essentials/app_icon_launch_splash/" %}} "App Icons")

- **Solar2D project**

#### How to update the tools

For **Kwik Editor**, use the **`kwik` CLI**: `kwik update <project>` fetches the latest
release, verifies the plugin asset's sha256, and overwrites `lua_modules/kwiksher/kwik`
and the related modules. The old `update_kwik.sh` / `update_kwik.bat` scripts have been
retired — see [Utilities]({{% relref "/kwik_CLI/utilities" %}}).


**Kwik Exporter extension** for Photoshop, download the latest ccx, and  double-click it. It will open Adobe Creative Cloud App in your computer

  When `com.kwiksher.kwik5.exporter-ps_PS.ccx` is updated, you can set up a new Kwik project with the latest modules. If publish images or scripts from the new version of kwik exporter, to an existing Solar2D project, the solar2D project should be updated as well.

#### Tips

You can rename "book" in the Photoshop and Solar2D/App folders to something more descriptive, like "game" or "myBook", and put your PSD files there.

```
├── BookServer
├── Photoshop
│   └── book
│       ├── landscape.psd
│       └── portrait.psd
├── Solar2D
│   ├── App
│   │   └── book   <==== published images/lua files go here
│   ├── LaunchScreen.storyboardc
│   ├── Images.xcassets
│   ├── jp.lproj
│   ├── plugin
│   │   ├── assets
│   │   ├── extlib
│   │   ├── installer
│   │   ├── commands
│   │   ├── controller
│   │   ├── components
│   │   ├── editor
│   │   ├── en.lproj
│   │   ├── template
│   │   ├── test
│   │   └── server
│   ├── build.settings
│   ├── config.lua
│   ├── Icon-osx.icns
│   ├── Icon-win32.ico
│   ├── LaunchScreen.storyboardc
│   ├── main.lua
│   ├── main.lua.debug
│   └── mySplashScreen.png
```

- **bookstore.lua**

  You can specify book folder names to ignore in `bookstore.lua`.

  > The following book folders exist in the kwik5tmplt repository:

  <img src="{{< ref-img "./img/2025-01-18-16-45-08.png" >}}" width="400" class="popup-image">

  ```lua
  local M = {
    bookignored = {"animation", "asset", "interaction", "keyboard", "lingualSample", "mybook", "page", "physics", "replacement", "shape"}
  }
  ```

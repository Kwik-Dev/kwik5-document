---
title: "Install & Setup"
chapter: true
weight: 2
---

Kwik requires Adobe Photoshop and Solar2D, with Microsoft Visual Studio Code as the recommended code editor.

- [System Requirements](introduction/system_requirements/)

  **Note:**
  Android Studio is optional, but **Xcode is required** for building apps on iOS/Mac.

[kwik5-project-template](https://github.com/Kwik-Dev/kwik5-project-template/releases)

- Step 1: Install the Kwik exporter
- Step 2: Set up the Kwik exporter with your project folder
  - (Optional) Step 2-1: Install the Kwik modules with the `kwik` CLI
- Step 3: Run the Solar2D simulator with the code published by the Kwik exporter

## Step 1 – Install the Photoshop UXP Plugin (.ccx)

You can download the Kwik exporter plugin for Photoshop from the releases page of this repository:

  - https://github.com/Kwik-Dev/kwik5-project-template/releases/latest/download/com.kwiksher.kwik5.exporter_PS.ccx

    - Download the `.ccx` file and double-click it to install.
    - The Creative Cloud app will open and prompt you to install—click the install button.

      <img src="{{< ref-img "./img/2025-03-23-15-47-42.png" >}}" width="800" class="popup-image">

      Click "Yes" if prompted.

      <img src="{{< ref-img "./img/2025-03-23-15-48-24.png" >}}" width="800" class="popup-image">

      Open Photoshop.

      <img src="{{< ref-img "./img/2025-03-23-15-49-01.png" >}}" width="600" class="popup-image">


## Step 2 – Using the Kwik Exporter in Photoshop

Open the exporter from `Plugins > Kwik Exporter` in Photoshop. The exporter needs to know:

  1. Your project root directory (e.g., `~/Documents/GitHub/kwik5-project-template/`)
  2. The `Photoshop/{book}` folder containing your `.psd` files
  3. The `Solar2D/App/{book}` folder where images and Lua files will be published

  <img src="{{< ref-img "./img/2025-03-23-15-59-19.png" >}}" width="600" class="popup-image">

1. Go to the Settings tab

    In "New Project," set your project name and book name.

    <img src="{{< ref-img "./img/2025-07-14-12-46-19.png" >}}" width="600" class="popup-image">

    - Click "Create" > "New Kwik Project"

      <img src="{{< ref-img "./img/2025-07-14-12-44-43.png" >}}" width="600" class="popup-image">

      Use the "Browse" button to select your destination folder, then click "Export" to create the new project.

   - Open your project folder in Finder (Mac) or File Explorer (Windows)

      <img src="{{< ref-img "./img/2025-07-17-11-19-50.png" >}}" width="600" class="popup-image">

      The first time, click "Show Folder" to reveal the folder.

      <img src="{{< ref-img "./img/2025-07-17-11-28-47.png" >}}" width="400" class="popup-image">

      <img src="{{< ref-img "./img/2025-07-14-12-52-36.png" >}}" width="1200" class="popup-image">

      ### (Optional) Install the Kwik modules with the `kwik` CLI

        A fresh project cannot run until `Solar2D/lua_modules/kwiksher/kwik` exists.
        That used to be the job of `update_kwik.sh` (Mac) and `update_kwik.bat`
        (Windows); **those scripts have been retired.** The `kwik` command-line tool
        installs the modules natively:

        ```bash
        kwik install <project>       # asks before it writes; the default answer is no
        kwik update <project>        # or refresh an existing project
        ```

        `kwik install` resolves the release, verifies the plugin asset's sha256, swaps
        `lua_modules/kwiksher`, and installs the four Simulator **skins** into the
        machine-global skins directory. There is no script path — `--installer` was
        removed, and passing it is a usage error.

        See [Kwik CLI]({{% relref "/get_started/kwik_CLI" %}}),
        [Installing kwik]({{% relref "/kwik_CLI/install" %}}) and
        [Utilities]({{% relref "/kwik_CLI/utilities" %}}).

        <img src="{{< ref-img "./img/2025-07-18-10-27-19.png" >}}" width="600" class="popup-image">

        [Solar2D URL scheme](https://github.com/Kwik-Dev/kwik5-project-template/blob/main/README.md)

        You can enter a URL like this in your browser on Windows:

      ```
      solar2d://open?url=file://<PATH_TO_HOME>/Documents/GitHub/kwik5-project-template/Solar2D/main.lua&skin=KwikEditorLandscape
      ```

      > You can also create a web page that uses the Solar2D URL scheme to launch the simulator directly from your browser.

### Menu

1. Go to the Menu tab – Photoshop Files

    - Use the "Open" button to select the folder containing your `.psd` files.

      <img src="{{< ref-img "./img/2026-10-27-16-36-10.png" >}}" width="600" class="popup-image">

    - Click a PSD file name to open it.

      <img src="{{< ref-img "./img/2026-10-27-16-36-50.png" >}}" width="600" class="popup-image">


  More details in [Kwik Exporter > Menu](kwik_exporter#Menu), you also find [Publish Section](kwik_exporter#Publishing) in Kwik Exporter page

---

## Step 3 – Solar2D Simulator > main.lua

After publishing images and associated lua files for a Solar2D project with Kwik Exporter in Photoshop, you can open the solar2d project in Solar2D simulator.

Kwik Exporter has a button to open Solar2D simulator, you can use it or manually open Solar2D simulator app then select the `main.lua` file


<img src="{{< ref-img "./img/2024-11-22-19-36-23.png" >}}" width="400" class="popup-image">


### Main.lua

> Use vscode to edit the following configuration

For development, set `main.lua` to development mode and `config.lua` to adaptive. For production (device build), switch to production mode and set `config.lua` to letterbox. In production, you don't need the Kwik editor, so don't use development mode.

### config.lua

For the final device build, change the scale to `"letterbox"`:

scale = "adaptive" to "letterbox"

```lua
application = {
  content =
  {
    fps = 60,
    width = 320,
    height = 480,
    -- scale = "adaptive",
    scale = "letterbox",
    xAlign = "center",
    yAlign = "center",
```

### main.lua

Change `env.mode = "development"` to `"production"`.

> Production mode does not load the Kwik editor.

Edit `env.props` to update the book and page names to match your project.

> If the Kwik editor gives an error, try setting `env.restore = true` to recover with .bak files. Set it back to false after recovery.

By default in development, `turnOffNativeVideo` is set to `true` (videos won't play). Set it to `false` to enable video playback.

```lua
local env = require("env")
env.book   = "book"
env.goPage = "landscape"
env.lang   = ""
--
env.restore = false
--
env.mode = "development"
-- env.mode = "production"
-- env.mode = "debug" -- need kwik5-plugin src from kwiksher's repo

--
if env.mode == "development" or env.mode == "debug" then
  env.props = {
    name = env.book,
    editor = true,
    gotoPage = env.goPage,
    language = env.lang, -- empty string "" is for a single language project
    position = {x = 0, y = 0},
    gotoLastBook = false,
    unitTest = false,
    httpServer = false,
    showPageName = true,
    turnOffNativeVideo = true
  }
elseif env.mode == "production" then
  env.props = {
    name = env.book,
    editor = false,
    gotoPage = env.goPage,
    language = env.lang, -- empty string "" is for a single language project
    position = {x = 0, y = 0},
    gotoLastBook = false,
    unitTest = false,
    httpServer = false,
    showPageName = false,
    turnOffNativeVideo = false
  }
end
--
--
system.setTapDelay(0.2)
--
--
if env.setPlugin(env.mode)  then
  local kwik = require("kwiksher.kwik")
  --
  --display.setDefault( "background", 0.2, 0.2, 0.2, 0.1 )
  kwik.useGradientBackground()
  --

  if env.restore and  kwik.restore() then
    native.showAlert("kwik", "restored comment it out kwik.restore()")
    return
  end

  kwik.setCustomModule(
    "custom",
    {
      commands = {"myEvent"},
      components = {
        -- "align",
        "myComponent",
        "thumbnailNavigation",
        "index"
        -- "keyboardNavigation",
      }
    }
  )
  --
  kwik.bootstrap(env.props)
  --
end
```

### Update Kwik modules

Use the `kwik` CLI — it fetches the latest release, verifies the plugin asset's sha256, and overwrites the `lua_modules` folder in Solar2D:

```bash
kwik update <project>        # add --dry-run to preview, --exporter to also refresh the .ccx
```

See [Utilities]({{% relref "/kwik_CLI/utilities" %}}) for `kwik install` and
[Running a project]({{% relref "/kwik_CLI/run" %}}) for `kwik update`.

<img src="{{< ref-img "./img/2026-04-10-11-41-37.png" >}}" width="600" class="popup-image">

Go to [Kwik Editor](kwik_editor) section for more information what tools are available in Kwik Editor


### How to change the default book & page for editing?

for development, `gotoLastBook` is true. This has one drawback when you change env.book and env.page, it is sticking to the last page previously edited.

The solution is File > Clear Project Sandbox in Solar2D simulator


```lua
local env = require("env")
env.book   = "book"
env.goPage = "landscape"
env.lang   = ""
--
env.restore = false
--
env.mode = "development"
-- env.mode = "production"
-- env.mode = "debug" -- need kwik5-plugin src from kwiksher's repo

if env.mode == "development" or env.mode == "debug" then
  env.props = {
    name = env.book,
    editor = true,
    gotoPage = env.goPage,
    language = "", -- empty string "" is for a single language project
    position = {x = 0, y = 0},
    gotoLastBook = true,
    unitTest = true,
    httpServer = false,
    showPageName = true,
    turnOffNativeVideo = true
  }
```

<img src="{{< ref-img "./img/2025-08-24-11-18-00.png" >}}" width="600" class="popup-image">
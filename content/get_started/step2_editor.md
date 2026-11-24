---
title: "Kwik Editor"
chapter: true
weight: 5
---

you have published .psd files with kwik exporter. The images and the code for Solar2D are available in the output folder - App/book.

You can manually open Solar2D simulator with Solar2D/main.lua usually when not using kwik exporter in Photoshop.

### Solar2D Welcome Window > Open Project

  {{<img src="./img/2024-11-17-12-42-08.png" width="600" class="popup-image">}}


  Select **main.lua** and then click Corona Simulator in the context menu

  {{<img src="./img/2025-08-10-12-35-07.png" width="600" class="popup-image">}}

  {{<img src="./img/2025-08-10-12-36-22.png" width="1000" class="popup-image">}}

  > I use vscode' extension Run Terminal to load the simulator like this

  - mac

    ```json
    {"command":"\"/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator\" ./ -no-console YES",
    "name":"Solar2D"},
    ```

  - win

    ```
      {
      "command": "'C:\\Program Files (x86)\\Corona Labs\\Corona\\Corona Simulator.exe' -no-console  main.lua",
      "auto": true,
      },
    ```

 - #### startSolar2D scripts

      https://github.com/kwiksher/kwik5-project-template/tree/develop/Scripts

      you find startSolar2D.command for mac, and startSolar2D.bat for win in the develop branch of Scripts folder, it is set with the following env variables to run the simulator

      ```bash
      MAIN_DIR="Solar2D"
      MAIN_FILE="$MAIN_DIR/main.lua"
      SIMULATOR_BIN="/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator"
      ...
      ...
      (cd "$MAIN_DIR" && "$SIMULATOR_BIN" -no-console YES -skin "$SKIN" main.lua > "../$LOG" 2>&1 &)
      ```

      {{<img src="./img/2026-03-22-10-27-17.png" width="600" class="popup-image">}}

     for instance, you can run it in mac like this, this will open the simulator with 1x skin, if you omit --singleton means, if another simulator is already running, it will be killed and then starting a new simulator.

      ```
      bash ./Scripts/startSolar2D.command --scale 1x --singleton
      ```


  > [!INFO]
  > vscode copilot can run Solar2D simulator with the above command, and the copilot gets the output of error message if happens

### Simulator Skin

Kwik Editor skin is available. It has been installed by installer module in Solar2D folder automatically.

Please select it from **Simulator >  Window > View As**

The install skin is located in the following folder in Mac

{{<img src="./img/2025-08-10-12-37-57.png" width="1000" class="popup-image">}}


- env.props.scale

  for development or debug, you may use the skin 2x

  ```
  bash ./Scripts/startSolar2D.command --scale 2x --singleton
  ```


----

### main.lua

Kwik Editor in Solar2D simulator has a feature to open main.lua in Microsoft Visual Code (vscode). You can click `main.lua` label at the top next to the icons

{{<img src="./img/2025-08-10-12-40-08.png" width="600" class="popup-image">}}

You set the current page by setting env.goPage variable in main.lua. The env.mode "development" shows Kwik Editor, and env.mode = "production" won't show Kwik Editor.

> [!IMPORTANT]
> for the production, don't forget to edit config.lua 's scale to `letterbox` and the env.props's scale to 1
> See [Get started > sconfig lua](introduction/#configlua)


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
    scale      = 1,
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
    scale      = 1,
    turnOffNativeVideo = false
  }
end
--
--
system.setTapDelay(0.2)
--
--
if env.setPlugin(env.mode)  then
  if env.mode == "development" or env.mode == "debug" then
    local forceReloadModules = {
      "kwiksher.kwik.controller.ApplicationUI",
      "kwiksher.kwik.controller.scene",
      "kwiksher.kwik.controller.Application",
      "kwiksher.kwik.components.kwik.layer_image"
    }
    for i = 1, #forceReloadModules do
      package.loaded[forceReloadModules[i]] = nil
    end
  end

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

You can use toogle_mode.command for mac, and toogle_mode.bat for win in [kwik5-project-template' s develop branch, Scripts folder](https://github.com/kwiksher/kwik5-project-template/tree/develop/Scripts)


 - Set env.mode=production and scale=letterbox

    ```
    bash ./Scripts/toggle_mode.command prod
    ```

- Set env.mode=development and scale=adaptive

    ```
    bash ./Scripts/toggle_mode.command dev
    ```

    {{<img src="./img/2026-03-22-10-59-33.png" width="600" class="popup-image">}}

----

### Book & Page view

 <div style="display: flex;justify-content: space-evenly;width:200px">
{{<img src="./img/icons/openProject_over.png" width="48" class="popup-image">}}
{{<img src="./img/icons/toolLayer_over.png" width="48" class="popup-image">}}
{{<img src="./img/icons/actionsColor.png" width="48" class="popup-image">}}
{{<img src="./img/icons/toolAssets.png" width="48" class="popup-image">}}

</div>

 These icons switch the view to Book & Page view,component view with showing layer table view,  Action table view or Asset table view.


#### Book & Page

- book names and page names are listed

{{<img src="./img/2024-11-26-20-14-00.png" width="400" class="popup-image">}}


> [!TIP] how to ignore a book in App folder
>
>  App/bookstore.lua, add a folder name to M.bookignored table
>
>  {{<img src="./img/2024-11-19-11-42-14.png" width="600" class="popup-image">}}

### Component view

Layer names are listed in the layer table view

  {{<img src="./img/2024-11-17-12-58-11.png" width="1080" class="popup-image">}}

Then you can select a layer name to configure animation, button etc

#### Linear Animation

1. select Candice layer

  {{<img src="./img/2024-11-26-20-17-13.png" width="400" class="popup-image">}}

1. click **rocket** icon at the left vertical toolbar

  {{<img src="./img/icons/toolAnimColor_over.png" width="64" class="popup-image">}}

  {{<img src="./img/2024-11-17-13-00-26.png" width="400" class="popup-image">}}

1. click **linear** icon, it shows animation properties for editing

   {{<img src="./img/icons/animLinearColor_over.png" width="64" class="popup-image">}}
   {{<img src="./img/2024-11-17-13-01-50.png" width="1080" class="popup-image">}}

2. Cancel or Save to exit

#### Button

1. select one of readMe layer

   {{<img src="./img/2024-11-26-20-20-22.png" width="250" class="popup-image">}}


1. click **Arrow** icon at the left vertical toolbar

   {{<img src="./img/icons/toolInterColor_over.png" width="64" class="popup-image">}}

2. click **Button** icon , it shows button properties for editing

   {{<img src="./img/icons/intButtonColor_over.png" width="64" class="popup-image">}}
   {{<img src="./img/2024-11-26-20-22-55.png" width="400" class="popup-image">}}

   **_target** is set with the layer name.

   {{<img src="./img/2024-11-26-20-42-53.png" width="400" class="popup-image">}}

   you can click **onTap** property to attach an action.

  {{<img src="./img/2024-11-26-20-44-31.png" width="400" class="popup-image">}}

#### Action

{{<img src="./img/icons/actionsColor.png" width="64" class="popup-image">}}

1. click **action** icon at the top tool bar, then select **New**

    {{<img src="./img/2024-11-17-13-21-08.png" width="1000" class="popup-image">}}

1. input an action name, and select **Continue**, you see action editing panel

   {{<img src="./img/2024-11-17-13-26-02.png" width="1080" class="popup-image">}}

### Assets

  {{<img src="./img/icons/toolAssets.png" width="48" class="popup-image">}}

  assets folder in Solar2D project directory is the place you put media files like audio, particles, spritesheets, videos, www(html). In kwik editor, you set a link to it in a compnent's properties panel.

  For instance, playing a BGM, you can put a .mp3 file into assets/audios/long folder manually, then use kwik editor > audio to create a new audio object. For video replacement, .mp4 should be put in assets/videos folder, then choose one of .mp4 files for video replacement.

  > audios/short for a short event sounds, they are small enough for the entire file to be loaded in memory

  {{<img src="./img/2024-11-17-13-34-25.png" width="400" class="popup-image">}}


> [!IMPORTANT]
>  Manually copy media files to asset folders before using Kwik editor for Audio, Spritesheet, Video, Particles etc. See [The next section of Component & Asset](get_started/component_with_asset/) for more information

#### Audio

  from asset icon > Audio, you can select which audio should be used in the page.

   {{<img src="./img/2024-11-27-17-06-05.png" width="1080" class="popup-image">}}

  - if **autoPlay** is false, you need to make an action to play audio after saving the audio properties.

  Thunder is saved with **Save** button, and you see it in audio table of **component view**.


  > [!IMPORTANT]
  > Asset Table view lists the media files in assets folder for the book. Component Table view shows configured audio, spritesheet etc, ready to be loaded in the page.
  > <div style="display: flex;justify-content: space-evenly;width:200px">
  > {{<img src="./img/icons/toolLayer_over.png" width="48" class="popup-image">}} {{<img src="./img/icons/toolAssets.png" width="48" class="popup-image">}}
  > </div>



  {{<img src="./img/2024-11-26-20-58-37.png" width="400" class="popup-image">}}

  - Action > Audio > play

     {{<img src="./img/icons/actionsColor.png" width="48" class="popup-image">}}


    - click *_target* property. It will show you audio table to select one of them.

      click Thunder and save it.

    {{<img src="./img/2024-11-27-17-54-24.png" width="1080" class="popup-image">}}

    Action command **audio.play Thunder** is saved

    {{<img src="./img/2024-11-26-21-16-39.png" width="600" class="popup-image">}}

    Save the action

    The simulator is reloaded, and you see the new action in action table.

    {{<img src="./img/2024-11-26-21-17-50.png" width="200" class="popup-image">}}

  #### Edit button with onTap to execute an action

  Finally you can set the new action to a button's onTap event. Click **onTap** property of button, the action table appears for you to select one.

  For editing a component, while pressing **option** key, mouse click the component(class) name in layer table.

  {{<img src="./img/2024-11-26-21-31-27.png" width="1080" class="popup-image">}}

  1. click onTap

       {{<img src="./img/2024-11-26-21-22-42.png" width="200" class="popup-image">}}

  2. click audioAction

      {{<img src="./img/2024-11-27-17-58-36.png" width="400" class="popup-image">}}

  3.  audioAction is set

   {{<img src="./img/2024-11-26-21-23-12.png" width="400" class="popup-image">}}

  Save the button.

---


### TODO [Building and Distribution](https://docs.coronalabs.com/guide/distribution/buildSettings/index.html)

> [Live build](https://docs.coronalabs.com/guide/distribution/liveBuild/index.html), [HTML5](https://forums.solar2d.com/c/beta-testing/html5/96)

- [ ] disable the editor or only enable the editor simulator

  ```
  if ( system.getInfo( "environment" ) == "simulator" ) then
      print( "You're in the Solar2D Simulator." )
  end
  ```


---
title: "Lua Debugger"
chapter: true
weight: 80
translation: pending
translation_note: English body; Japanese pending
---

## Local Lua Debugger

For debugging with Local Lua Debugger, launch.json should be placed in your workspace folder. For instance,

{{<img src="./img/2022-12-26-13-41-14.png" width="600" class="popup-image">}}

{{<img src="./img/2022-12-26-13-41-51.png" width="600" class="popup-image">}}


Assuming Kwik projects are located in ~/Kwik folder and this is your workspace folder of Visual Studio Code. launch.json will be created under .vscode/ folder

- ~/Kwik/.vscode/launch.json

  > Corona Simulator.app is specified and ${file} is in the last argument

  this is for Mac

  ```json
    "version": "0.2.0",
    "configurations": [
      {
        "name": "Debug",
        "type": "lua-local",
        "request": "launch",
          "program": {
            "command": "/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator",
          },
          "args": [
            "-no-console"
            "YES"
            "-debug"
            "1"
            "-project"
            "${file}"
          ]
      }
    ]
  }
  ```

  for Windows

  ```json
  {
  "version": "0.2.0",
  "configurations": [{
      "name": "Debug",
      "type": "lua-local",
      "request": "launch",
        "program": {
          "command": "C:\\Program Files (x86)\\Corona Labs\\Corona\\Corona Simulator.exe",
        },
        "args": [
          "/no-console",
          "/debug",
          "${file}"
        ]
    }]
  }
  ```

- SingleBook project contains Photsohop/book/*.psd and lua files under Solar2D/src folder

  - ~/Kwik/SingleBook/Solar2D/src/main.lua

  {{<img src="./img/2022-12-26-13-47-35.png" width="300" class="popup-image">}}

- open main.lua in Visual Studio Code and press F5 (Run > Start Debugging)

  main.lua needs lldebugger.start()
  ```lua

  if os.getenv("LOCAL_LUA_DEBUGGER_VSCODE") == "1" then
    local lldebugger = loadfile(os.getenv("LOCAL_LUA_DEBUGGER_FILEPATH"))()
    lldebugger.start()
  end
  ```

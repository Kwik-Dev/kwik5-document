---
title: "Lua デバッガー"
chapter: true
weight: 80
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 5833488130cbf019
translated_at: "2026-12-16"
---

## ローカル Lua デバッガー

Local Lua Debuggerを使用してデバッグを行うには、launch.jsonをワークスペースフォルダ内に配置する必要があります。例えば、

{{<img src="./img/2022-12-26-13-41-14.png" width="600" class="popup-image">}}

{{<img src="./img/2022-12-26-13-41-51.png" width="600" class="popup-image">}}


Kwikプロジェクトが ~/Kwik フォルダにあり、そこが Visual Studio Code のワークスペースフォルダであると仮定します。この場合、launch.json は .vscode/ フォルダ内に作成されます。

- ~/Kwik/.vscode/launch.json

> Corona Simulator.app が指定されており、最後の引数に ${file} が含まれています

これはMac用です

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

Windows版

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

- SingleBookプロジェクトには、Solar2D/srcフォルダ内にPhotoshopのbook/*.psdファイルとLuaファイルが含まれています。

  - ~/Kwik/SingleBook/Solar2D/src/main.lua

{{<img src="./img/2022-12-26-13-47-35.png" width="300" class="popup-image">}}

- Visual Studio Code で main.lua を開き、F5 キーを押します（実行 > デバッグの開始）。

main.lua で lldebugger.start() を呼び出す必要があります。
  ```lua

  if os.getenv("LOCAL_LUA_DEBUGGER_VSCODE") == "1" then
    local lldebugger = loadfile(os.getenv("LOCAL_LUA_DEBUGGER_FILEPATH"))()
    lldebugger.start()
  end
  ```

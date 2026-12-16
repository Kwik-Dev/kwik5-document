---
title: "Visual Studio Code"
chapter: true
weight: 10
aliases:
  - "/introduction/vscode/"
translation: pending
translation_note: English body; Japanese pending
---

## VS Code


### for mac

https://code.visualstudio.com/docs/setup/mac

- Open the Command Palette (Cmd+Shift+P) and type 'shell
- command' to find the Shell Command: Install 'code' command in PATH command.

URLs

- https://code.visualstudio.com/docs/editor/command-line#_opening-vs-code-with-urls

  ```
  vscode://file/{full path to file}
  ```

### extensions
the following extensions help your coding with Solar2D simulator.

- Solar2D Autocomplete
- Solar2d Companion for Visual Studio Code
- Solar2D hex to normalized color

  ```lua
  color = #fff          -- becomes color = { 1.00, 1.00, 1.00 }
  color = #f8af          -- becomes color = { 1.00, 0.53, 0.67, 1.00 }
  color = #ff80a040      -- becomes color = { 1.00, 0.50, 0.63, 0.25
  ```

- Local Lua Debugger
- Run Terminal Command
- Lua Language Server

  https://github.com/elMuso/solar2d-definitions


---
## Run Terminal Command

this is a utility to run terminal commands. You can select a folder and right click opens a dialog to select a terminal command


{{<img src="./img/2022-12-26-13-58-22.png" width="300" class="popup-image">}}

{{<img src="./img/2022-12-26-13-58-56.png" width="600" class="popup-image">}}

You can add a terminal command to settings.json

{{<img src="./img/2022-12-26-13-59-41.png" width="500" class="popup-image">}}

{{<img src="./img/2022-12-26-14-00-39.png" width="500" class="popup-image">}}

for Mac

```json
{
  "command":"\"/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator\" ./ -no-console YES",
 "name":"Solar2D"
},

```

---
## Misc

- batch rename

  https://marketplace.visualstudio.com/items?itemName=JannisX11.batch-rename-extension

## Terminal Color

User or Workspace settings > workbench.colorCustomizations, then edit in settings.json

- https://glitchbone.github.io/vscode-base16-term/#/google-light

  {{<img src="./img/2025-02-28-14-21-26.png" width="600" class="popup-image">}}


  ```json
  "workbench.colorCustomizations": {
    "terminal.foreground": "#00FF00",
    "terminal.background": "#000080",
    "terminal.ansiBlack": "#4f4f4f",
    "terminal.ansiBlue": "#96cbfe",
    "terminal.ansiCyan": "#c6c5fe",
    "terminal.ansiGreen": "#a8ff60",
    "terminal.ansiMagenta": "#ff73fd",
    "terminal.ansiRed": "#ff6c60",
    "terminal.ansiWhite": "#eeeeee",
    "terminal.ansiYellow": "#ffffb6",
    "terminal.ansiBrightBlack": "#7c7c7c",
    "terminal.ansiBrightBlue": "#b5dcff",
    "terminal.ansiBrightCyan": "#dfdffe",
    "terminal.ansiBrightGreen": "#ceffac",
    "terminal.ansiBrightMagenta": "#ff9cfe",
    "terminal.ansiBrightRed": "#ffb6b0",
    "terminal.ansiBrightWhite": "#ffffff",
    "terminal.ansiBrightYellow": "#ffffcc",
    "terminal.selectionBackground": "#363983",
    "terminalCursor.foreground": "#ffa560"
  }
```
---
title: "Visual Studio Code"
chapter: true
weight: 10
aliases:
  - "/introduction/vscode/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 37f23158f5a08cc3
translated_at: "2026-12-16"
---

## VS Code


### macOS用

https://code.visualstudio.com/docs/setup/mac

- コマンドパレット（Cmd+Shift+P）を開き、「shell」と入力してください
- Shell Command: 'code' コマンドを PATH に追加するには、Install 'code' command を実行してください。

URL

- https://code.visualstudio.com/docs/editor/command-line#_opening-vs-code-with-urls

  ```
  vscode://file/{full path to file}
  ```

### 拡張機能
以下の拡張機能は、Solar2D シミュレーターでのコーディングをサポートします。

- Solar2D オートコンプリート
- Visual Studio Code 用 Solar2D Companion
- Solar2Dの16進数カラーから正規化カラーへの変換

  ```lua
  color = #fff          -- becomes color = { 1.00, 1.00, 1.00 }
  color = #f8af          -- becomes color = { 1.00, 0.53, 0.67, 1.00 }
  color = #ff80a040      -- becomes color = { 1.00, 0.50, 0.63, 0.25
  ```

- ローカル Lua デバッガー
- ターミナルコマンドを実行
- Lua Language Server

https://github.com/elMuso/solar2d-definitions


---
## ターミナルコマンドを実行

これはターミナルコマンドを実行するためのユーティリティです。フォルダを選択して右クリックすると、ダイアログが表示され、実行するターミナルコマンドを選択できます。


{{<img src="./img/2022-12-26-13-58-22.png" width="300" class="popup-image">}}

{{<img src="./img/2022-12-26-13-58-56.png" width="600" class="popup-image">}}

settings.json にターミナルコマンドを追加できます。

{{<img src="./img/2022-12-26-13-59-41.png" width="500" class="popup-image">}}

{{<img src="./img/2022-12-26-14-00-39.png" width="500" class="popup-image">}}

macOS用

```json
{
  "command":"\"/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator\" ./ -no-console YES",
 "name":"Solar2D"
},

```

---
## その他

- 一括リネーム

https://marketplace.visualstudio.com/items?itemName=JannisX11.batch-rename-extension

## ターミナルカラー

ユーザーまたはワークスペースの設定 > workbench.colorCustomizations を開き、settings.json で編集してください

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
---
title: "システム要件"
chapter: true
weight: 1
translation: machine
translated_model: gemma4:26b-mlx
source_hash: dc1169b31b26fbe9
translated_at: "2026-12-16"
---

Adobe Photoshop と Solar2D をインストールしてください

  - Adobe Photoshop

      https://www.adobe.com/products/photoshop.html

    - (オプション) UXP Developer Tool

      [Products > UXP for Adobe Photoshop > Plugins > Quickstart Guide > Developer Tool > Installation](https://developer.adobe.com/photoshop/uxp/2022/guides/devtool/installation/)


  - Solar2D

    - [はじめに](https://docs.coronalabs.com/guide/start/index.html)
      - [Solar2Dのインストール — macOS](https://docs.coronalabs.com/guide/start/installMac/index.html)
      - [Solar2Dのインストール — Windows](https://docs.coronalabs.com/guide/start/installWin/index.html)

    On Windows, install the **Windows** Simulator and drive it from a WSL
    terminal — PowerShell and `cmd.exe` are not supported, and a Linux Simulator
    inside WSL is not an option. See
    [Windows (WSL)]({{% relref "kwik_CLI/windows_wsl" %}}).

    - [Building & Distribution](https://docs.coronalabs.com/guide/distribution/index.html) では、各プラットフォームの依存関係について説明しています
      - Apple
        - iOS
        - macOS
        - Apple TV
      - Android
        - Kindle Fire
      - Win32 - Visual Studio Code

    https://code.visualstudio.com/download

    there is a command in Kwik editor to open a .lua file for editing in vscode. So please use Visual Studio Code for editing a Solar2D project

## Photoshopの環境設定

環境設定 > Plugins

- デベロッパーモード
- ジェネレーターを有効にする

{{<img src="./img/2025-07-16-15-52-15.png" width="1600" class="popup-image">}}


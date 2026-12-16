---
title: "Android Solar2D Simulator ビルド"
chapter: true
weight: 3
translation: machine
translated_model: gemma4:26b-mlx
source_hash: fa830fe6f8655b5b
translated_at: "2026-12-16"
---

Android

```
keytool -genkey -v -keyalg RSA -keystore ‾yyyyy/xxxx.keystore -alias [app name] -validity 10000
```

adb devices

> 権限がない場合は、USBデバッグを有効にしてから再度お試しください。

adb install -r .apk

adb logcat | grep "Corona :"

- macOS

  ```
  open "corona://open?url=file:///$(pwd)/&skin=kwikEditorLandscape&no-console=YES&no-welcome=YES"
  open "corona://open?url=file:///$(pwd)/&skin=iPadPro&no-console=YES&no-welcome=YES"
  open "corona://open?url=file:///$(pwd)/&skin=iPhoneX&no-console=YES&no-welcome=YES"
  ```

- PowerShell

  ```
  Start-Process "file:///$((Get-Item -Path .\).FullName)"
  ```



"C:\Program Files\Corona Labs\Corona\Corona Simulator.exe" /skin="iPhone X" /no-console "C:\path\to\your\project\main.lua"

エクスポート機能の `startSolar2D.bat` は廃止され、新たに `kwik run` が導入されました。これにより、バッチファイルで手動で行っていた以下の3つの操作が自動化されます — 実行中の Simulator を終了する (`--singleton`)、スキンを選択する (`--skin`)、そしてコンソールの出力をログに保持する (`-no-console YES`) ことです。

  ```bat
  kwik run --editor --singleton --skin iPhoneX
  ```

`--singleton`は`taskkill`ループ、`--skin`はテンプレート化されたスキンを指し、出力はコンソールウィンドウではなく`<project>/.kwik/logs/simulator.log`に送られます。`--singleton`はエディターのワークフロー（`--editor`、またはそれを意味する`--scale`）に属しているため、単独で実行するフラグではありません。
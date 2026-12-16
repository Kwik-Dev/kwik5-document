---
title: "Android Solar2D Simulator Build"
chapter: true
weight: 3
translation: pending
translation_note: English body; Japanese pending
---

Android

```
keytool -genkey -v -keyalg RSA -keystore ‾yyyyy/xxxx.keystore -alias [app name] -validity 10000
```

adb devices

> if unauthorized, enable usb debug and then try it again

adb install -r .apk

adb logcat | grep "Corona  :"

- mac

  ```
  open "corona://open?url=file:///$(pwd)/&skin=kwikEditorLandscape&no-console=YES&no-welcome=YES"
  open "corona://open?url=file:///$(pwd)/&skin=iPadPro&no-console=YES&no-welcome=YES"
  open "corona://open?url=file:///$(pwd)/&skin=iPhoneX&no-console=YES&no-welcome=YES"
  ```

- power shell

  ```
  Start-Process "file:///$((Get-Item -Path .\).FullName)"
  ```



  "C:\Program Files\Corona Labs\Corona\Corona Simulator.exe" /skin="iPhone X" /no-console "C:\path\to\your\project\main.lua"

  The exporter's `startSolar2D.bat` is gone; `kwik run` is what replaced it, and it does the
  three things that batch file did by hand — kill a running Simulator (`--singleton`), pick the
  skin (`--skin`), and keep the console output (`-no-console YES`, into the log):

  ```bat
  kwik run --editor --singleton --skin iPhoneX
  ```

  `--singleton` is the `taskkill` loop, `--skin` is the templated skin, and the output goes to
  `<project>/.kwik/logs/simulator.log` instead of a console window. `--singleton` belongs to the
  editor workflow (`--editor`, or `--scale`, which implies it), so it is not a bare-run flag.
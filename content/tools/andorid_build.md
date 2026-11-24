---
title: "Android Solar2D Simulator Build"
chapter: true
weight: 3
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

  startSolar2D.bat

  ```bat
  @echo off
  set APP_NAME=Corona Simulator.exe
  set APP_FOLDER=C:\Program Files (x86)\Corona Labs\Corona\
  cd %APP_FOLDER%
  rem /f first word
  for /f %%i in ('tasklist 2^>^&1') do (
      if /i %%i==Corona (
          taskkill /im "Corona Simulator.exe" /f
          taskkill /im "Corona.Console.exe" /f
          goto ENDLOOP;
      )
  )
  :ENDLOOP
  {{^closeCorona}}
  {{#tmp}}
  start  "" "{{corona}}" "{{projPath}}\temp\main.lua"
  {{/tmp}}
  {{^tmp}}
  start  "" "{{corona}}" "{{projPath}}\build4\main.lua"
  {{/tmp}}
  {{/closeCorona}}
  ```
---
title: App Icon Launch/Splash image
weight: 20
aliases:
  - "/get_started/app_icon_launch_splash/"
---

[Solar2D document: Building and Distribution
](https://docs.coronalabs.com/guide/distribution/index.html)



Sample files

- Photoshop/icon/desktop
- Photoshop/icon/icon_splash_launch-assets
- Photoshop/icon/icon_splash_launch.psd

  {{<img src="./img/2024-11-14-12-08-10.png" width="400" class="popup-image">}}

> **Status: implemented.** `kwik icon` (SPEC.md §29, `docs/ICONS.md` in `kwik5-CLI`)
> generates everything on this page from one source image. The tables below are what
> it writes; they are also the reference if you prefer to cut the images by hand.

## One source image → every icon (`kwik icon`)

The tables below are the target matrix, not a workflow. The CLI owns it, from a
single square source image:

```bash
kwik icon new art/app-icon.png            # writes Photoshop/icon/ (PSD + every image)
kwik icon render Photoshop/icon           # re-cut everything after editing the PSD
kwik icon install Photoshop/icon          # copy into Solar2D/ (Images.xcassets, res/, …)
kwik icon check Photoshop/icon            # sizes + the iOS no-alpha rule (exit 3)
```

Every subcommand, flag and exit code is in the command reference:
[`kwik icon`]({{% relref "/kwik_CLI/utilities#kwik-icon" %}}).

* **The PSD is the source of truth.** `icon.psd` (1024 × 1024) is layered with reserved
  names — `background`, `icon`, and optionally `foreground` (Android ≥ 26) and `splash`;
  layers starting with `_` are ignored, so the 66/108 safe-zone guides live in the file.
  Edit it in Photoshop, run `kwik icon render`, and every image is re-cut from it.
* **Two Android icon sets, not one.** `< 26` gets `ic_launcher.png` (48–192 px);
  `≥ 26` gets `ic_launcher_foreground.png` (108–432 px) whose artwork is pre-scaled into
  the 66/108 safe zone, plus `mipmap-anydpi-v26/ic_launcher.xml` and the background
  colour in `values/values.xml`.
* **iOS icons are written opaque**, because the App Store rejects an alpha channel in
  `Icon-1024.png` — the one rule that silently fails a submission.
* **`Icon-osx.icns` needs `iconutil`** (macOS only), so the CLI builds it on a Mac and
  leaves `desktop/icon.iconset/` for anyone who has to do it elsewhere.

| target | what it writes |
|:--|:--|
| `ios` | `Icon-{40,58,76,80,87,120,152,167,180,1024}.png` + `Contents.json` |
| `android` | the two `mipmap-*` sets above, `mipmap-anydpi-v26/ic_launcher.xml`, `values/values.xml` |
| `launch` | `Launch.png` 512, `Launch@2x.png` 1024, `Launch@3x.png` 1536 |
| `splash` | `mySplashScreen.png` 1536 × 1536 |
| `desktop` | `icon_16…1024.png`, `icon.iconset/`, `Icon-osx.icns`, `Icon-win32.ico` |
| `store` (opt-in) | `AppStore-1024.png`, `PlayStore-512.png`, `play-feature-1024x500.png` |

Defaults are `10 %` padding, `contain` fit, no baked rounded corners (iOS and the Android
adaptive foreground mask themselves), so a full-bleed logo — the most common icon
mistake — takes an explicit flag.


## iOS

  [Managing Xcode Assets](https://docs.coronalabs.com/guide/distribution/xcAssets/index.html)

  Images.xcassets
  | ||
  |:--|--:|
  |Icon-40.png	| 40 × 40|
  |Icon-58.png	| 58 × 58|
  |Icon-76.png	| 76 × 76|
  |Icon-80.png	| 80 × 80|
  |Icon-87.png	| 87 × 87|
  |Icon-120.png	| 120 × 120|
  |Icon-152.png	| 152 × 152|
  |Icon-167.png	| 167 × 167|
  |Icon-180.png	| 180 × 180|
  |Icon-1024.png	| 1024 × 1024|

  - ios_icon.psd

  ```
  40 x 40 Icon-40.png, 58 x 58 Icon-58.png, 76 x 76 Icon-76.png, 80 x 80 Icon-80.png, 87 x 87 Icon-87.png, 120 x 120 Icon-120.png, 152 x 152 Icon-152.png, 167 x 167 Icon-167.png, 180 x 180 Icon-180.png, 1024 x 1024 Icon-1024.png
  ```

### Launch Screen

https://docs.coronalabs.com/guide/distribution/buildSettings/index.html#launch-screen-ios

- LaunchScreen.storyboardc
- LaunchImage.xcodeproj

  https://docs.coronalabs.com/guide/distribution/launchFile/index.html

  ||
  |:--|
  |Launch@2x.png|
  |Launch@3x.png|
  |Launch.png 512x512|

  ```
  512 x 512 Launch.png, 1024 x 1024 Launch@2x.png, 1536 x 1536 Launch@3x.png
  ```

----
## Android

  [What are Adaptive Icons](https://docs.coronalabs.com/guide/distribution/androidResources/index.html#android-8-and-later)

  AndroidResources/res/

  <26

  | Folder | Icon Name | Android Version | Width | Height |
  |---|---|---|---|---|
  | mipmap-mdpi | ic_launcher.png | < 26 | 48 | 48 |
  | mipmap-hdpi | ic_launcher.png | < 26 | 72 | 72 |
  | mipmap-xhdpi | ic_launcher.png | < 26 | 96 | 96 |
  | mipmap-xxhdpi | ic_launcher.png | < 26 | 144 | 144 |
  | mipmap-xxxhdpi | ic_launcher.png | < 26 | 192 | 192 |

  >=26

  | Folder | Icon Name | Android Version | Width | Height |
  |---|---|---|---|---|
  |mipmap-mdpi  | ic_launcher_foreground.png | >= 26 | 108 | 108 |
  | | ic_launcher_background.png | >= 26 | 108 | 108 |
  |mipmap-hdpi | ic_launcher_foreground.png | >= 26 | 162 | 162 |
  | | ic_launcher_background.png | >= 26 | 162 | 162 |
  | mipmap-xhdpi | ic_launcher_foreground.png | >= 26 | 216 | 216 |
  | | ic_launcher_background.png | >= 26 | 216 | 216 |
  |mipmap-xxhdpi  | ic_launcher_foreground.png | >= 26 | 324 | 324 |
  | | ic_launcher_background.png | >= 26 | 324 | 324 |
  |mipmap-xxxhdpi | ic_launcher_foreground.png | >= 26 | 432 | 432 |
  | | ic_launcher_background.png | >= 26 | 432 | 432 |

  - android_icon_25.psd

  ```
  48 x 48 ic_launcher_48x48.png, 72 x 72 ic_launcher_72x72.png, 96 x 96 ic_launcher_96x96.png, 144 x 144 ic_launcher_144x144.png, 192 x 192 ic_launcher_192x192.png
  ```

  - android_icon_26.psd

  ```
  108 x 108 ic_launcher_108x108.png, 162 x 162 ic_launcher_162x162.png, 216 x 216 ic_launcher_324x324.png, 324 x 324 ic_launcher_324x324.png, 432 x 432 ic_launcher_432x432.png
  ```

---

## Splash Screen

https://docs.coronalabs.com/guide/distribution/buildSettings/index.html#splash-screen

||
|:--|
|mySplashScreen.png 1536x1536|


---

## MacOS

  [How to manually create icns files using iconutil?](https://stackoverflow.com/questions/12306223/how-to-manually-create-icns-files-using-iconutil/20703594#20703594)

  Icon-osx.icns
  ||
  |:--|
  |icon_16x16.png|
  |icon_16x16@2x.png|
  |icon_32x32.png|
  |icon_32x32@2x.png|
  |icon_128x128.png|
  |icon_128x128@2x.png|
  |icon_256x256.png|
  |icon_256x256@2x.png|
  |icon_512x512.png|
  |icon_512x512@2x.png|

  - desktop_icon.psd

  ```
  16 x 16 icon_16x16.png, 32 x 32 icon_32x32.png, 48 x 48 icon_48x48.png, 64 x 64 icon_64x64.png, 128 x 128 icon_128x128.png, 256 x 256 icon_256x256.png, 512 x 512 icon_512x512.png, 1024 x 1024 icon_1024x1024.png
  ```

  - mac_icon.command

  ```
  rm -r icon.iconset
  cp -r desktop_icon-assets icon.iconset
  cd icon.iconset
  rm icon_48x48.png
  cp icon_32x32.png icon_16x16@2x.png
  mv icon_64x64.png icon_32x32@2x.png
  cp icon_256x256.png icon_128x128@2x.png
  cp icon_512x512.png icon_256x256@2x.png
  mv icon_1024x1024.png icon_512x512@2x.png
  cd ..
  iconutil --convert icns --output Icon-osx.icns icon.iconset
  ```
##  Windows

  [https://doc.qt.io/qt-6/appicon.html#setting-the-application-icon-on-windows](https://doc.qt.io/qt-6/appicon.html)

  Icon-win32.ico
  ||
  |:--|
  |icon_16x16.png|
  |icon_32x32.png|
  |icon_48x48.png|

  - win_icon.bat

  ```
  set MYDIR=desktop_icon-assets
  set ICON_FILE=Icon-win32.ico
  convert ./%MYDIR%/icon_16x16.png ./%MYDIR%/icon_32x32.png ./%MYDIR%/icon_48x48.png %ICON_FILE%
  ```

---
ref

- /Applications/Corona/SampleCode/Interface/DesktopWindow


  - https://docs.coronalabs.com/guide/distribution/androidResources/index.html

- [Kwik4: Desktop Icons and Device build](https://kwiksher.com/doc/kwik_tutorial/tv_desktop/#icons-and-device-build)
- [Microsoft: Icons (Design basics) ](https://learn.microsoft.com/en-us/windows/win32/uxguide/vis-icons)


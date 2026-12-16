---
title: アプリのアイコン、起動画面（スプラッシュ画像）
weight: 20
aliases:
  - "/get_started/app_icon_launch_splash/"
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 94d62e6792fc536a
translated_at: "2026-12-16"
---

[Solar2D ドキュメント: ビルドと配布](https://docs.coronalabs.com/guide/distribution/index.html)



サンプルファイル

- Photoshop/icon/desktop
- Photoshop/icon/icon_splash_launch-assets
- Photoshop/icon/icon_splash_launch.psd

{{<img src="./img/2024-11-14-12-08-10.png" width="400" class="popup-image">}}

> **ステータス：実装済み** `kwik icon` (SPEC.md §29, `docs/ICONS.md` in `kwik5-CLI`) は、このページのすべての要素を1枚のソース画像から生成します。以下の表は書き出される内容を示しています。画像をすべて手動で切り出したい場合は、この表をリファレンスとして活用してください。

## 1枚のソース画像から、すべてのアイコンを生成 (`kwik icon`)

以下の表はターゲットマトリックスを示すものであり、ワークフローではありません。単一の正方形のソース画像から、kwik-CLI がこれらを生成します。

```bash
kwik icon new art/app-icon.png            # writes Photoshop/icon/ (PSD + every image)
kwik icon render Photoshop/icon           # re-cut everything after editing the PSD
kwik icon install Photoshop/icon          # copy into Solar2D/ (Images.xcassets, res/, …)
kwik icon check Photoshop/icon            # sizes + the iOS no-alpha rule (exit 3)
```

すべてのサブコマンド、フラグ、および終了コードは、コマンドリファレンスに記載されています：[`kwik icon`]({{% relref "/kwik_CLI/utilities#kwik-icon" %}})。

* **PSDがマスターデータとなります。** `icon.psd` (1024 × 1024) は、`background`、`icon`、およびオプションで `foreground` (Android ≥ 26) と `splash` という予約済みの名前を持つレイヤー構造になっています。`_` で始まるレイヤーは無視されるため、66/108 のセーフゾーンガイドはこのファイル内に保持されます。Photoshop で編集した後、`kwik icon render` を実行すれば、すべての画像がその PSD に基づいて再カットされます。
* Androidのアイコンセットは1つではなく、2つ用意されています。`< 26`には`ic_launcher.png`（48–192 px）が、`≥ 26`には、アートワークが66/108のセーフゾーンに合わせて事前にリサイズされた`ic_launcher_foreground.png`（108–432 px）に加え、`mipmap-anydpi-v26/ic_launcher.xml`と`values/values.xml`の背景色が適用されます。
* **iOSのアイコンは不透明で作成する必要があります。** App Storeでは`Icon-1024.png`内のアルファチャンネルが拒否されるためです。これは、申請が静かに失敗してしまう唯一のルールです。
* **`Icon-osx.icns`には`iconutil`が必要です**（macOSのみ）。そのため、CLIはMac上でビルドを行い、それ以外の環境で作業する必要がある方のために`desktop/icon.iconset/`を残しておきます。

| ターゲット | 書き込まれる内容 |
|:--|:--|
| `ios` | `Icon-{40,58,76,80,87,120,152,167,180,1024}.png` + `Contents.json` |
| `android` | 上記の2つの `mipmap-*` セット、`mipmap-anydpi-v26/ic_launcher.xml`、`values/values.xml` |
| `launch` | `Launch.png` 512, `Launch@2x.png` 1024, `Launch@3x.png` 1536 |
| `splash` | `mySplashScreen.png` 1536 × 1536 |
| `desktop` | `icon_16…1024.png`, `icon.iconset/`, `Icon-osx.icns`, `Icon-win32.ico` |
| `store` (オプトイン) | `AppStore-1024.png`, `PlayStore-512.png`, `play-feature-1024x500.png` |

デフォルト設定は、パディング `10 %`、フィット `contain`、角丸の焼き込みなし（iOSおよびAndroidのadaptive foreground maskが自動で行うため）となっています。そのため、ロゴが画面いっぱいに広がってしまうという、アイコン作成で最もよくあるミスを防ぐには、明示的なフラグの設定が必要です。


## iOS

[Xcodeアセットの管理](https://docs.coronalabs.com/guide/distribution/xcAssets/index.html)

Images.xcassets
|  |  |
|:--|--:|
| Icon-40.png | 40 × 40 |
| Icon-58.png | 58 × 58 |
| Icon-76.png | 76 × 76 |
| Icon-80.png | 80 × 80 |
| Icon-87.png | 87 × 87 |
| Icon-120.png | 120 × 120 |
| Icon-152.png | 152 × 152 |
| Icon-167.png | 167 × 167 |
| Icon-180.png | 180 × 180 |
| Icon-1024.png | 1024 × 1024 |

  - ios_icon.psd

  ```
  40 x 40 Icon-40.png, 58 x 58 Icon-58.png, 76 x 76 Icon-76.png, 80 x 80 Icon-80.png, 87 x 87 Icon-87.png, 120 x 120 Icon-120.png, 152 x 152 Icon-152.png, 167 x 167 Icon-167.png, 180 x 180 Icon-180.png, 1024 x 1024 Icon-1024.png
  ```

### 起動画面

https://docs.coronalabs.com/guide/distribution/buildSettings/index.html#launch-screen-ios

- LaunchScreen.storyboardc
- LaunchImage.xcodeproj

https://docs.coronalabs.com/guide/distribution/launchFile/index.html

|  |
|:--|
| Launch@2x.png |
| Launch@3x.png |
| Launch.png 512x512 |

  ```
  512 x 512 Launch.png, 1024 x 1024 Launch@2x.png, 1536 x 1536 Launch@3x.png
  ```

----
## Android

[アダプティブアイコンとは](https://docs.coronalabs.com/guide/distribution/androidResources/index.html#android-8-and-later)

AndroidResources/res/

  <26

| フォルダ | アイコン名 | Android版 | 幅 | 高さ |
|---|---|---|---|---|
| mipmap-mdpi | ic_launcher.png | 26 < | 48 | 48 |
| mipmap-hdpi | ic_launcher.png | 26 < | 72 | 72 |
| mipmap-xhdpi | ic_launcher.png | 26 < | 96 | 96 |
| mipmap-xxhdpi | ic_launcher.png | 26 < | 144 | 144 |
| mipmap-xxxhdpi | ic_launcher.png | 26 < | 192 | 192 |

> =26

| フォルダ | アイコン名 | Android版 | 幅 | 高さ |
|---|---|---|---|---|
| mipmap-mdpi | ic_launcher_foreground.png | 26以上 | 108 | 108 |
|  | ic_launcher_background.png | 26以上 | 108 | 108 |
| mipmap-hdpi | ic_launcher_foreground.png | 26以上 | 162 | 162 |
|  | ic_launcher_background.png | 26以上 | 162 | 162 |
| mipmap-xhdpi | ic_launcher_foreground.png | 26以上 | 216 | 216 |
|  | ic_launcher_background.png | 26以上 | 216 | 216 |
| mipmap-xxhdpi | ic_launcher_foreground.png | 26以上 | 324 | 324 |
|  | ic_launcher_background.png | 26以上 | 324 | 324 |
| mipmap-xxxhdpi | ic_launcher_foreground.png | 26以上 | 432 | 432 |
|  | ic_launcher_background.png | 26以上 | 432 | 432 |

  - android_icon_25.psd

  ```
  48 x 48 ic_launcher_48x48.png, 72 x 72 ic_launcher_72x72.png, 96 x 96 ic_launcher_96x96.png, 144 x 144 ic_launcher_144x144.png, 192 x 192 ic_launcher_192x192.png
  ```

  - android_icon_26.psd

  ```
  108 x 108 ic_launcher_108x108.png, 162 x 162 ic_launcher_162x162.png, 216 x 216 ic_launcher_324x324.png, 324 x 324 ic_launcher_324x324.png, 432 x 432 ic_launcher_432x432.png
  ```

---

## スプラッシュスクリーン

https://docs.coronalabs.com/guide/distribution/buildSettings/index.html#splash-screen

|  |
|:--|
| mySplashScreen.png 1536x1536 |


---

## macOS

[iconutilを使用してicnsファイルをマニュアルで作成する方法](https://stackoverflow.com/questions/12306223/how-to-manually-create-icns-files-using-iconutil/20703594#20703594)

Icon-osx.icns
|  |
|:--|
| icon_16x16.png |
| icon_16x16@2x.png |
| icon_32x32.png |
| icon_32x32@2x.png |
| icon_128x128.png |
| icon_128x128@2x.png |
| icon_256x256.png |
| icon_256x256@2x.png |
| icon_512x512.png |
| icon_512x512@2x.png |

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
|  |
|:--|
| icon_16x16.png |
| icon_32x32.png |
| icon_48x48.png |

  - win_icon.bat

  ```
  set MYDIR=desktop_icon-assets
  set ICON_FILE=Icon-win32.ico
  convert ./%MYDIR%/icon_16x16.png ./%MYDIR%/icon_32x32.png ./%MYDIR%/icon_48x48.png %ICON_FILE%
  ```

---
参照

- /Applications/Corona/SampleCode/Interface/DesktopWindow


  - https://docs.coronalabs.com/guide/distribution/androidResources/index.html

- [Kwik4: デスクトップアイコンとデバイスビルド](https://kwiksher.com/doc/kwik_tutorial/tv_desktop/#icons-and-device-build)
- [Microsoft: アイコン（デザインの基本）](https://learn.microsoft.com/en-us/windows/win32/uxguide/vis-icons)


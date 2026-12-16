---
title: "macOS"
chapter: true
weight: 30
translation: pending
translation_note: English body; Japanese pending
---

### macOS

Icon

* assets/DeskTopIcon/Icon-osx.icns

these .ico and .icns files are created with the following commands in Terminal app. Please make icon_xx.png files and install image magic to Window PC


* mac_icon.command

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
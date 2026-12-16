---
title: "Win32"
chapter: true
weight: 30
translation: pending
translation_note: English body; Japanese pending
---

### Win32

Icon

* assets/DeskTopIcon/Icon-win32.ico

* win_icon.bat

```
set MYDIR=desktop_icon-assets
set ICON_FILE=Icon-win32.ico
magick ./%MYDIR%/icon_16x16.png ./%MYDIR%/icon_32x32.png ./%MYDIR%/icon_48x48.png %ICON_FILE%
```

Image Magick
http://www.imagemagick.org/

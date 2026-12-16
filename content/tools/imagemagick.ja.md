---
title: "ImageMagick"
chapter: true
weight: 60
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 4f7a509e0fabd36f
translated_at: "2026-12-16"
---


## GraphicsMagickのセットアップ

* Macユーザーの方は、まずGraphicsMagickをダウンロードしてインストールしてください。macOSであれば、Homebrewを使用するのが簡単です。

    ```
    brew install graphicsmagick
    ```

* Windowsユーザーの方は、http://www.graphicsmagick.org/download.htmlからインストーラーをダウンロードできます。

    **GraphicsMagick-X.X.XX-Q8-win32-dll.exe** should work for you.

### 背景をJPEGとして保存

[snowman sample](../essentials/snowman/index.html#background-as-jpeg)をご覧ください。背景のPNGをJPEGに変換するためのスクリプトは以下の通りです。

- [convert_background_to_jpeg.lua](https://github.com/Kwik-Dev/kwik5-sample-books/blob/develop/convert_background_to_jpeg.lua)

### rename_image.sh x.png

  ```sh
  #!/bin/bash
    # Function to check if a program is installed
    function is_installed() {
      command -v "$1" >/dev/null 2>&1
    }

    # Check if imagemagick is installed
    if ! is_installed "convert"; then
      echo "Error: ImageMagick is not installed. Please install it using your package manager."
      exit 1
    fi

    # Get the filename without extension
    filename="${1%.*}"

    # Check if a filename was provided
    if [ -z "$filename" ]; then
      echo "Error: Please provide a filename as an argument."
      exit 1
    fi

    # Rename to x@4x.png
    mv "$1" "$filename@4x.png"

    # Resize to 50% and rename to x@2x.png
    convert -resize 50% "$filename@4x.png" "$filename@2x.png"

    # Resize to 25% and rename to x.png
    convert -resize 25% "$filename@2x.png" "$filename.png"

    echo "Successfully renamed and resized the image."
  ```

### マスクを作成

    https://blog.kyubuns.dev/entry/2022/12/07/185311

   ```sh
   background=$(convert input.png -format %c histogram:info:- | sort -rn | head -n 1 | xargs echo | cut -f 2 -d' ')
   convert input.png -fuzz 10% -transparent rgb$background tmp1.png
   convert tmp1.png -fill 'rgb(255,255,255)' -colorize 100 -background 'rgb(0,0,0)' -alpha remove output.png
   ```

### exec_magic.command

  ```sh
  OUTPUT="{{filename}}"
  PROJPATH="{{path}}"
  SANDPATH="{{tmp}}"
  BINPATH="{{bin}}"
  LOOP={{loop}}
  DELAY=50

  # 25= 4 fps

  export MAGICK_HOME="$BINPATH"
  export PATH="$MAGICK_HOME/bin:$PATH"
  export DYLD_LIBRARY_PATH="$MAGICK_HOME/lib/"
  chmod u+x "$MAGICK_HOME/bin/convert"
  convert -loop $LOOP -delay $DELAY "$SANDPATH"/capture_*.png $PROJPATH/"$OUTPUT".gif
  ```
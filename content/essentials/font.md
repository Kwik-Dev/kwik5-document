---
title: Fonts
weight: 111
summary: "Custom fonts in a Kwik book: Roboto and Noto Sans JP, fetching the pinned files with kwik font, and the Japanese-font options."
---


check the available device font names using [native.getFontNames().](https://docs.coronalabs.com/api/library/native/getFontNames.html)

[custom fonts](https://docs.coronalabs.com/guide/system/customFont/index.html) TrueType (.ttf) and OpenType (.otf) fonts are theoretically supported


You can download the **Roboto** font files directly from **Google Fonts**. This is the official and most reliable source for the font. It's a free-to-use font under the Apache License v2.0, so you can use it in your commercial or personal projects without any issue.

### How to Get and Use the Font

1.  **Download the Font**: Visit the [Google Fonts page for Roboto](https://fonts.google.com/specimen/Roboto). Click the **"Download family"** button in the top right corner. This will download a `.zip` file containing all the font weights and styles (Thin, Light, Regular, Medium, Bold, etc.) in `.ttf` or `.otf` format.
2.  **Extract the Files**: Unzip the downloaded file. You'll find a folder containing the individual font files (e.g., `Roboto-Regular.ttf`, `Roboto-Bold.ttf`, etc.).
3.  **Add to Your Solar2D Project**: Copy the specific `.ttf` or `.otf` font files you need into your Solar2D project directory. It's a good practice to place them in a dedicated `fonts` subfolder.
4.  **Reference in Code**: In your `main.lua` or other code files, you can now reference the font by its filename. For example:
    ```lua
    local myText = display.newText( "Hello World!", 100, 100, "Roboto-Regular.ttf", 24 )
    ```
5.  **Test**: Run your project in the Solar2D simulator. Since you are using a custom font file that is part of your project, it will render correctly on the simulator and on all devices, ensuring a consistent look and feel across platforms.


> Apple's license agreement for the San Francisco font is very strict. It states that the font is to be used solely for creating user interfaces for software products that run on Apple's operating systems (iOS, macOS, etc.).

----

## Fetching fonts with `kwik font`

The CLI replaces the old `Scripts/fetch_google_fonts.sh`. That script's two
`google/fonts` base URLs now return 404, so the CLI pins sources that still serve the
same files under the script's exact names and verifies each one:

```bash
kwik font                        # the pinned catalog: name, sha256, source (offline)
kwik font fetch                  # all seven files
kwik font fetch --font Roboto-Regular --font NotoSansJP-Regular
kwik font fetch --dry-run        # say what would be written, and where
```

The catalog is the same seven files the script fetched:

| Family | Files |
|---|---|
| Roboto (Apache-2.0) | `Roboto-Regular.ttf`, `Roboto-Bold.ttf`, `Roboto-Italic.ttf`, `Roboto-Medium.ttf` |
| Noto Sans JP (SIL OFL) | `NotoSansJP-Regular.ttf`, `NotoSansJP-Bold.ttf`, `NotoSansJP-Medium.ttf` |

- every download is checked against its `sha256`; a file that already matches is
  reported `skipped`, so a second run changes nothing (`--force` re-downloads);
- the default target is `Solar2D/App/<book>/assets/fonts` when a book resolves, and
  `Solar2D/fonts` otherwise — the old script's location. `--target <dir>` overrides
  it;
- `list` (the default) needs no project and no network.

Full flags and exit codes: [`kwik font`]({{% relref "/kwik_CLI/utilities" %}}#kwik-font).

## Japanese fonts

As Japanese fonts are much larger and more complex than Latin-based fonts, due to the number of characters (kanji, hiragana, katakana).

### 1. Font Squirrel
Font Squirrel has a section dedicated to fonts tagged as "Japanese." You can find some free Japanese fonts there, such as **Soukou Mincho**. However, the collection is limited, and you should always double-check the license for each specific font, as not all fonts on the site are under the same open-source license.

### 2. Bunny Fonts
Bunny Fonts is an excellent option for finding open-source Japanese fonts. As a proxy for Google Fonts, it includes popular Japanese font families like **Noto Sans JP** and **Noto Serif JP**, which are designed to cover a wide range of CJK (Chinese, Japanese, Korean) characters and are licensed under the SIL Open Font License, making them perfect for your use case.

### 3. Google Fonts (Still the Best Option)
Even though you asked for alternatives, it's worth noting that **Google Fonts** has the most extensive and well-maintained collection of open-source Japanese fonts. They are meticulously designed and have broad character set support. The most well-known are:

* **Noto Sans JP**: A clean, modern sans-serif font family.
* **Noto Serif JP**: A traditional serif font family that pairs well with Noto Sans JP.
* Other options like **M Plus 1p**, **Kosugi Maru**, and **Sawarabi Mincho** are also available.

### Other Great Resources for Japanese Fonts:

* **Free Japanese Fonts**: This site specializes in free-to-use Japanese fonts, many of which are under commercial-friendly licenses. You can find a variety of styles, from traditional Mincho and Gothic to more unique, handwritten-style fonts.
* **Fontesk**: This site curates a collection of fonts from various sources, including some open-source Japanese ones. It's a good place to discover new fonts and check their licenses before use.

When you download a Japanese font, be aware that the file size will be significantly larger than a Latin-based font like Roboto due to the large number of characters. This is normal and something to consider for your app's final size.

## Roboto

Roboto is the default recommendation for a Solar2D app: Apache-2.0, clean, and neutral,
and it carries both a UI voice and a storybook voice. A **minimal set** keeps the APK/IPA
small; add a weight only when the design asks for it.

### ⭐ Recommended minimal set

1. **Roboto-Regular.ttf** — the body font: story paragraphs, dialog, menu labels, general UI.
2. **Roboto-Bold.ttf** — headings, buttons, character names, emphasis.

That is enough for most apps. Add **one** third file only if you need it:

- **Roboto-Italic.ttf** — quotes, hints, placeholders, styled narration;
- **Roboto-Medium.ttf** — the friendlier choice for a kids' app or a storybook UI:
  heavier than Regular, softer than Bold, so labels feel solid without shouting. Italic is
  rarely useful for young readers and can cost readability on small screens.

Thin, Light, Black and Condensed are branding decisions, not a default. `kwik font fetch`
installs all four Roboto files (`Regular`, `Bold`, `Italic`, `Medium`), so trying a third
one costs a directory entry, not another download.

### 📁 Folder structure

```
project/
  fonts/
    Roboto-Regular.ttf
    Roboto-Bold.ttf
    Roboto-Medium.ttf     # or Roboto-Italic.ttf
```

Reference a font by name, relative to the project root — the extension is optional:

```lua
local title = display.newText( "Hello World!", 100, 100, "fonts/Roboto-Bold", 24 )
local body  = display.newText( "Story text…",   100, 140, "fonts/Roboto-Regular.ttf", 18 )
```

The path is relative to the project root (`Solar2D/`). A file in `Solar2D/fonts/` is
`"fonts/Roboto-Regular"`; one fetched into the book's own folder — the CLI's default target
when a book resolves — is `"App/<book>/assets/fonts/Roboto-Regular"`.

## Example: the `font` page in biscuit-comes-home

`biscuit_design/font` in the reference project sets the same sentence four times: the device
font, then three installed files.

- `native.systemFont` — nothing bundled;
- `fonts/Roboto-Regular` — Apache-2.0;
- `fonts/Roboto-Bold` — Apache-2.0;
- `fonts/NotoSansJP-Regular` — SIL OFL. The line reads **ビスケットがいえにきた** (“Biscuit came
  home”), set one size down so its 11 glyphs stay inside the box.

{{<img src="./img/font-page.png" width="600" class="popup-image">}}

The page is generated, not hand-edited: `Scripts/design_build.sh` has a `font` step that runs
`kwik font fetch --target Solar2D/fonts --font Roboto-Regular --font Roboto-Bold --font
NotoSansJP-Regular`, then writes each row with `kwik layer add … --class text` and `kwik layer
set … font=fonts/Roboto-Regular`. Nothing is checked in — `Solar2D/fonts/` is gitignored — so a
fresh clone gets the page by fetching. The book's page sweep records it like every other page:
framing PASS, 0 errors.

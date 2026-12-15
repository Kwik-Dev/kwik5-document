---
title: Navigation thumbnails
weight: 110
summary: "Set up the page-thumbnail navigation strip: where its images live, how to place it (horizontal or vertical), how to leave a page out, and how to show/hide it."
---

The book's navigation strip is a scroll view of page thumbnails, built by
`custom/components/thumbnailNavigation.lua` (a common component, listed in
`Solar2D/main.lua`), which renders the strip in
`custom/components/page_navigation.lua`. This page covers setup, placement and the images
it draws; for the action that shows and hides it, see [Show/Hide
Navigation]({{% relref "/kwik_editor/actions/Page/show_hide_navigation" %}}).

## Set it up in your own book

`kwik5-sample-actions` **`Page`** book is the worked example — four scenes (`page`,
`page01`, `page02`, `page03`), a strip on the page frame's bottom edge, one trigger per
action. Copy its wiring in this order.

**1. The two components must exist.** They ship with the project template; a project made
before them can copy them from `Kwik-Dev/kwik5-project-template` (note: `kwik update`
refreshes `Solar2D/lua_modules` only, never `Solar2D/custom/`):

```
Solar2D/custom/components/thumbnailNavigation.lua   -- per-book style + the opener
Solar2D/custom/components/page_navigation.lua       -- the strip; show()/hide()/isVisible
```

`Solar2D/main.lua` already registers the first one as a common component, so every page
builds it:

```lua
kwik.setCustomModule("custom", {
  commands = { "myEvent" },
  components = { "myComponent", "thumbnailNavigation", "index" },
})
```

**2. The strip lists the book's scenes, not its files.** It reads
`UI.props.scenes`, i.e. `Solar2D/App/<book>/index.lua`. In the sample:

```lua
-- Solar2D/App/Page/index.lua
local scenes = { "page", "page01", "page02", "page03" }
return scenes
```

Add pages the normal way; the strip picks them up with no further edit:

```bash
kwik page add Page page04 --no-layer
```

**3. Give every scene a thumbnail** (see [Which files it reads](#which-files-it-reads)
below). In the sample these are placeholders written by `Scripts/nav_thumbnails.py`;
production uses the exporter:

```bash
kwik exporter publish --thumbnails     # App/<book>/assets/thumbnails/<psd name>.png
```

**4. Add the show/hide action and a trigger.** The action exists in the Page catalogue;
the trigger is a layer whose class relays the tap:

```bash
kwik command add showHideNavigation --book Page --pages page \
  --actions '[{"command":"page.showHideNavigation","params":{"mode":""}}]'

kwik layer add navToggle --book Page --pages page \
  --shape new_text --size 120x40 --x 360 --y 700 --class button \
  --action onTap=showHideNavigation
```

`mode` is `""` (toggle), `"show"` or `"hide"`. Sizes are **content pixels**: the page
frame is 480×320 there (the 1920×1280 design frame ÷4), which is why the buttons in the
sample are 120×40 and not page-sized.

**5. Open it by tap.** The small triangle `thumbnailNavigation` creates is the opener; its
corner is configurable (see `openButton` below). Without any tap — useful in a terminal —
the plugin's interaction endpoint runs the same path:

```bash
kwik interact send navToggle --book Page --page page   # needs env.props.httpServer = true
```

**6. Check the whole thing.** The sample asserts scene list, thumbnails, show/hide on the
strip's own alpha, taps on the real button layers, autoPlay, `page03` and `reload`:

```bash
cd ~/GitHub/kwik5-sample-actions
./Scripts/verify-nav.sh          # [navcheck] lines + RESULT PASS/FAIL
```

### The Page book, page by page

All four captures are editor mode: the strip sits **inside the green page frame** (the
stage rectangle), on its bottom edge. It normally hides itself when a page is shown — it is
held open here so the strip is visible next to the page content.

`page` is the control page. `NAV` toggles the strip, `NEXT` scrolls the book to `page02`,
`RELOAD` reloads the current page, `AUTO` starts auto page turning; the strip lists all four
scenes, with the current one dimmed.

{{<img src="./img/navigation-page.png" width="600" class="popup-image">}}

`page01`–`page03` are the navigation targets: a coloured plate per page, `BACK`
(`gotoPage` PREVIOUS) in the top-right, and the same strip with the current page dimmed.

{{<img src="./img/navigation-page01.png" width="600" class="popup-image">}}

{{<img src="./img/navigation-page02.png" width="600" class="popup-image">}}

{{<img src="./img/navigation-page03.png" width="600" class="popup-image">}}

The blue triangle at the frame’s bottom-right is the opener; its corner is the
`openButton` setting below.

## Horizontal or vertical, and where it sits

`direction` picks an edge of a **stage rectangle**, and the strip is laid along that edge:

| `direction` | strip runs | thickness |
|---|---|---|
| `"top"` (default) | horizontally, top edge | `thumbnailHeight/4 + 2×spacer` |
| `"bottom"` | horizontally, bottom edge | same |
| `"left"` | vertically, left edge | `thumbnailWidth/4 + 2×spacer` |
| `"right"` | vertically, right edge | same |

`spacer` is 10 px inside `page_navigation.lua`. The stage rectangle is:

- **editor mode** — the page frame the editor draws as the green guide,
  `(contentWidth-480)/2, (contentHeight-320)/2`, 480×320: the box design coordinates are
  mapped into. So the strip sits *inside* the page you are laying out.
- **editor off** — there is no guide, so the rectangle is the safe area and the strip hugs
  the screen edges in the shipped app.

Per-book placement lives in `custom/components/thumbnailNavigation.lua`:

```lua
local navigationProps = {
  -- the sample: bottom edge, bigger tiles, opener tucked into the frame's bottom-right
  Page = {
    direction      = "bottom",
    thumbnailWidth  = 1920/5,   -- drawn at /4 → 96 px wide
    thumbnailHeight = 1280/5,   -- drawn at /4 → 64 px tall
    openButton = { anchor = "bottomRight", margin = 28, size = 22 },
  },

  -- a vertical strip down the right edge
  Catalogue = {
    direction      = "right",
    thumbnailWidth  = 1920/10,
    thumbnailHeight = 1280/10,
    openButton = { anchor = "bottomLeft" },   -- keep it clear of the strip
  },
}
```

`direction` is fixed for the book; a strip cannot mix horizontal and vertical. Changing it
only needs a page reload — no page files are touched.

> Keep the opener on the opposite side from the strip (`bottomRight` for a bottom strip,
> `bottomLeft` for a right-hand one), otherwise the triangle sits under the thumbnails
> while the strip is open.

## Ignoring a page

`exclude` takes scene names. An excluded scene is **not drawn** in the strip; it stays in
`index.lua`, still loads, and `gotoPage` can still reach it:

```lua
local navigationProps = {
  Page = {
    direction = "bottom",
    exclude   = { "page02" },        -- page02 exists but has no tile
  },
}
```

The names are the entries of `App/<book>/index.lua`, not page-folder paths and not layer
names. Two details:

- the **current** page is always in the list but drawn dimmed and not tappable; `exclude`
  is for pages that should not appear at all (covers, credits, hidden branches);
- excluding every scene leaves an empty strip; to remove the strip from a book entirely,
  use `navigationProps[book] = false` instead.

## Which files it reads

```
Solar2D/App/<book>/assets/thumbnails/<scene>.png
```

- one file per **scene**, where the scene name is an entry of
  `Solar2D/App/<book>/index.lua` — not a page folder, not a layer;
- loaded as `app.props.thumbDir .. scene .. ".png"`, with
  `thumbDir = "App/<book>/assets/thumbnails/"` (`kwik/controller/index.lua`);
- the strip draws each entry at `thumbnailWidth / 4` × `thumbnailHeight / 4`; with the
  defaults (`1920/10` and `1280/10`) that is **48×32**, and the source PNG is expected
  full-page (1920×1280). Solar2D does the downscaling, so there is no separate small size
  to generate;
- a scene with no file is drawn as a **text label** of the scene name, which is the
  symptom of a renamed page: the strip still works, it just stops looking like a book.

The same folder also holds the shop cover used by `bookCollection.lua`
(`App/<book>/assets/thumbnails/<book.image>`), so do not delete it wholesale.

## How they are produced

By the **Photoshop exporter**, on Publish:

```bash
kwik exporter publish --thumbnails       # every selection the panel holds
kwik exporter export p1 p2 --thumbnails  # just these pages
```

`export.selections{thumbnails=true}` makes the panel open each PSD and
`doc.saveAs.png` it as `App/<book>/assets/thumbnails/<psd name>.png`, at full document
size (the resize call is deliberately commented out — the runtime does the scaling). The
name is the PSD file name, so **the PSD must be named after the scene**. Nothing renames
it afterwards, and nothing checks it against `index.lua`.

This is a different thing from the previews in the **Photoshop Files** list, which come
from the PSD's embedded thumbnail or from `psd_thumbnails.py` (`<page>/thumbnail.jpg`).
`--thumbnails` does not touch those.

Without Photoshop, a placeholder generator is fine while laying out: the sample's
`Scripts/nav_thumbnails.py` writes a labelled plate per scene.

## Options

`custom/components/thumbnailNavigation.lua` carries one style for every book, overridable
per book by its App name:

```lua
local navigationProps = {
  -- myBook = false,                              -- no strip at all
  -- myBook = { direction = "bottom", exclude = {"page1"} },
}
```

| key | meaning |
|---|---|
| `direction` | `top`, `bottom` (horizontal) or `left`, `right` (vertical) — which edge of the stage rectangle the strip sits on; default `top` |
| `exclude` | scene names to leave out of the strip |
| `alpha` | background opacity of the strip (`0` = thumbnails only) |
| `backColor` | background colour, `{r, g, b}` |
| `thumbnailWidth` / `thumbnailHeight` | strip geometry; each thumbnail is drawn at `/4` |
| `openButton` | the triangle that opens the strip: `{ anchor = "topLeft"\|"topRight"\|"bottomLeft"\|"bottomRight", margin = 28, size = 22 }`, or explicit `x`/`y` in content coordinates. Default is `topLeft`, `10,10` — under the editor's layer panel in editor mode, hence `bottomRight` in the sample |

An unknown book gets the defaults (top strip, 48×32 tiles, opener top-left); a book sets
`false` to opt out. The styles are resolved once per book and cached, so changing
`navigationProps` needs a simulator relaunch.

## Checking it

`kwik5-sample-actions` boots the `Page` book on its control page and asserts the whole
feature, including that every scene resolves its thumbnail:

```bash
cd ~/GitHub/kwik5-sample-actions
./Scripts/verify-nav.sh          # [navcheck] lines + RESULT PASS/FAIL
```

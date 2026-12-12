---
title: Navigation thumbnails
weight: 110
summary: "The navigation strip is one PNG per scene: Solar2D/App/<book>/assets/thumbnails/<scene>.png, produced by the exporter's Publish ▸ thumbnails."
---

The book's navigation strip is a scroll view of page thumbnails, built by
`custom/components/thumbnailNavigation.lua` (a common component, listed in
`Solar2D/main.lua`). This page is about the **images** it draws; for the action that
shows and hides it, see [Show/Hide Navigation]({{% relref
"/kwik_editor/actions/Page/show_hide_navigation" %}}).

## Which files it reads

```
Solar2D/App/<book>/assets/thumbnails/<scene>.png
```

- one file per **scene**, where the scene name is an entry of
  `Solar2D/App/<book>/index.lua` — not a page folder, not a layer;
- loaded as `app.props.thumbDir .. scene .. ".png"`, with
  `thumbDir = "App/<book>/assets/thumbnails/"` (`kwik/controller/index.lua`);
- the strip draws each entry at `thumbnailWidth / 4` × `thumbnailHeight / 4`; with the
  defaults (`1920/10` and `1280/10` that is 192×128) the drawn size is **48×32**, and the
  source PNG is expected full-page (1920×1280). Solar2D does the downscaling, so there is
  no separate small size to generate;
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

This is a different thing from the previews in the panel's **Photoshop Files** list,
which come from the PSD's embedded thumbnail or from `psd_thumbnails.py`
(`<page>/thumbnail.jpg`). `--thumbnails` does not touch those.

## Where the strip sits

The strip aligns to a **stage rectangle**, not blindly to the window:

- **editor mode** — the page frame the editor draws as the green guide
  (`(contentWidth-480)/2, (contentHeight-320)/2`, 480×320: the box `app.getPosition()`
  maps design coordinates into). `direction = "top"` puts it on the frame's top edge,
  `"bottom"` on the frame's bottom edge, and the opener triangle is placed inside the
  same rectangle;
- **editor off** — there is no guide, so the rectangle is the safe area and the strip
  hugs the screen edges.

That is what keeps a strip usable in both: inside the page while you are laying pages
out, at the screen edge in the shipped app.

## Options

`custom/components/thumbnailNavigation.lua` carries one style for every book, overridable
per book by its App name:

```lua
local navigationProps = {
  -- bookFree = { direction = "bottom", exclude = {"page1"} },
  -- myBook   = false,                      -- no navigation strip at all
}
```

| key | meaning |
|---|---|
| `direction` | `top`, `bottom`, `left` or `right` — which edge of the stage rectangle the strip sits on (default `top`) |
| `exclude` | scene names to leave out of the strip |
| `alpha` | background opacity of the strip (`0` = thumbnails only) |
| `backColor` | background colour, `{r, g, b}` |
| `thumbnailWidth` / `thumbnailHeight` | strip geometry; each thumbnail is drawn at `/4` |
| `openButton` | the little triangle that opens the strip: `{ anchor = "topLeft"\|"topRight"\|"bottomLeft"\|"bottomRight", margin = 28, size = 22 }`, or explicit `x`/`y` in content coordinates. Default is `topLeft`, `10,10` — which sits under the editor's layer panel in editor mode, hence `bottomRight` in the sample |

## Checking it

`kwik5-sample-actions` boots the `Page` book on its control page and asserts the whole
feature, including that every scene resolves its thumbnail:

```bash
cd ~/GitHub/kwik5-sample-actions
./Scripts/verify-nav.sh          # [navcheck] lines + RESULT PASS/FAIL
```

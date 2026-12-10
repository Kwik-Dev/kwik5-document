# HANDOFF — Property Pickers & Helpers docs

Status: first draft done for **Animation → Blink**. The rest of the component classes are still to do.
This file is the recipe, the source map, and the TODO inventory. It is deliberately outside
`content/`, so Hugo never publishes it.

Published page: `content/kwik_editor/components/property-pickers/_index.md` (+ `img/`).

Preview: **only `http://localhost:1313`**, served from this repo. Never open another port. If :1313
serves stale content, restart it:

```sh
pkill -f "hugo server --port 1313"
cd ~/GitHub/kwik5-document
nohup hugo server --port 1313 --bind 127.0.0.1 --disableFastRender >/tmp/hugo1313.log 2>&1 &
```

Check: `curl -s -o /dev/null -w "%{http_code}\n" http://localhost:1313/kwik_editor/components/property-pickers/`

---

## 1. What the doc is about

In the Kwik editor, every props panel row is a **label + native text field**. Typing edits the value;
**tapping the label** can instead open a picker, a table, a popup, or toggle a boolean. That mapping is
the closed table `M.handler` in the plugin. The doc must, per class page:

1. show a screenshot of the class editor open on a real sample page,
2. mark which labels have a helper and which are plain fields,
3. say what each handler actually does for that class,
4. show the picker screenshots for the interesting ones.

## 2. Source map — read these, don't guess

| Thing | Path (kwik5-plugin) |
| --- | --- |
| The handler table (single source of truth) | `kwik/editor/parts/basePropsControl.lua` → `M.handler` |
| Label → handler key selection | `kwik/editor/parts/baseProps.lua` → `M:setHandler` |
| Per-class overrides (`onTapLayerSet`, `onTapPosXYSet`, `onTapActionSet`) | `kwik/editor/parts/classProps.lua` (and `kwik/editor/physics/classProps.lua`) |
| Class prop definitions shown in the panel | `kwik/editor/<class>/model.lua` (`props`, `breadcrumbs`, `refrencePoint`), `kwik/editor/animation/filterProps.lua`, `pathProps.lua`, `breadCrumbProps.lua`, `referencePoint.lua`, `kwik/editor/action/actionCommandPropsTable.lua` |
| The actual property values for the sample | `kwik5-sample-books/Solar2D/App/<book>/components/<page>/layers/*.lua` (`M.properties`, `M.from`, `M.to`, `M.layerOptions`) |
| Pickers | `kwik/editor/picker/*.lua` (`easing`, `filters`, `referencePoint`, `checkbox_responsive`, `eyedropper`, `gotoSceneEffect`, `gotoScenePageName`, `name`, `confirmation`, `jsonSelector`) |
| Pickers that live in `parts/` | `parts/imagePicker.lua`, `anchorPopupController.lua`, `valuePopupController.lua`, `buttonContext.lua`, `layerTable.lua`, `selectors.lua` |
| Class list / tool icons | `kwik/editor/model.lua` → `layerTools` |

Handler keys are exactly the keys of `M.handler`: `url`, `layer`, `color`, `audio`, `imageFile`,
`action`, `posXY`, `group`, `variable`, `valueType`, `boundaries`, `easing`, `filters`, `anchor`,
`valuePopup`, `pageEffect`, `pageName`, `referencePoint`, `attachToEdge`, `boolean`, `numFrames`.

`boundaries` is currently reached by no prop — say so if you document it.

## 3. Capture recipe (this is the part worth reusing)

### 3.1 The editor does not start in Component View

The Simulator opens on the **book table + page table**. The props panels only exist after:

1. component view is opened (`selectors.componentSelector:onClick(true, "layerTable")` — the `toolLayer`
   icon in the top bar),
2. a layer with a class is selected in the layer table,
3. the class tool is opened (`editor.selector.selectTool`).

The live CLI (`kwik editor select-page`, `select`) does **not** open the component view, so
`select --table layerTable` fails with `layer not found` until it is open. That is why the tour below
drives the editor from inside the app.

### 3.2 Prepare the sample book (backup first)

```sh
cd ~/GitHub/kwik5-sample-books/Solar2D
cp main.lua /tmp/main.lua.orig          # restore from this at the end
# set the target book/page at the top of main.lua:
#   env.book = "animation"
#   env.page = "blink"
# keep env.mode = "development"
```

`lua_modules/kwiksher` must stay the symlink to `../../../kwik5-plugin`; a copied checkout breaks it.

### 3.3 Temporary tour harness

Create `Solar2D/tour_doc.lua` (delete afterwards) and append this to the end of `main.lua`:

```lua
-- temporary doc tour
local _tour = system.pathForFile("tour_doc.lua", system.ResourceDirectory)
if _tour then dofile(_tour) end
```

`tour_doc.lua` — a file-command loop, so screenshots are deterministic instead of click-timed:

```lua
local function ack(s)
  local f = io.open("/tmp/kwik_tour_ack", "w"); if f then f:write(tostring(s or "ok")); f:close() end
end
local App = require(kwikGlobal.ROOT .. "controller.Application")
local UI, selectors, helper, classProps, referencePointPanel, actionbox

local function findObj(panel, name)
  for i = 1, #((panel and panel.objs) or {}) do
    if panel.objs[i].text == name then return panel.objs[i] end
  end
end

local function closeAll()
  pcall(function() require(kwikGlobal.ROOT.."editor.picker.easing"):destroy() end)
  pcall(function() require(kwikGlobal.ROOT.."editor.picker.filters"):destroy() end)
  pcall(function() require(kwikGlobal.ROOT.."editor.picker.referencePoint"):hide() end)
  pcall(function() require(kwikGlobal.ROOT.."editor.picker.checkbox_responsive"):destroy() end)
  pcall(function() require(kwikGlobal.ROOT.."editor.picker.gotoSceneEffect"):hide() end)
  pcall(function() require(kwikGlobal.ROOT.."editor.picker.gotoScenePageName"):hide() end)
  pcall(function() require(kwikGlobal.ROOT.."editor.parts.anchorPopupController").hide(classProps) end)
  pcall(function() require(kwikGlobal.ROOT.."editor.parts.valuePopupController").hide(classProps) end)
  pcall(function() require(kwikGlobal.ROOT.."editor.parts.buttonContext"):hide() end)
  pcall(function() require(kwikGlobal.ROOT.."editor.parts.imagePicker"):hide() end)
  pcall(function() require(kwikGlobal.ROOT.."editor.parts.layerTable"):hide() end)
  pcall(function() require(kwikGlobal.ROOT.."editor.parts.selectors").componentSelector:onClick(false) end)
end

local function bind()
  local app = App.get()
  if not app or not app.scene or not app.scene.UI then return false end
  local u = app.scene.UI
  if not (u and u.editor and u.editor.currentBook) then return false end
  UI = u
  selectors = require(kwikGlobal.ROOT.."editor.parts.selectors")
  helper = require("Test.helper")
  classProps = require(kwikGlobal.ROOT.."editor.parts.classProps")
  referencePointPanel = require(kwikGlobal.ROOT.."editor.animation.referencePoint")
  actionbox = require(kwikGlobal.ROOT.."editor.parts.actionbox")
  helper.init {
    selectors = selectors, UI = UI,
    bookTable = require(kwikGlobal.ROOT.."editor.parts.bookTable"),
    pageTable = require(kwikGlobal.ROOT.."editor.parts.pageTable"),
    layerTable = require(kwikGlobal.ROOT.."editor.parts.layerTable"),
    actionTable = require(kwikGlobal.ROOT.."editor.action.actionTable"),
    buttons = require(kwikGlobal.ROOT.."editor.parts.buttons"),
  }
  return true
end

-- setup defaults; change layer/class for each page
local LAYER, CLASS, TOOL = "rect_0", "blink", "blink"

local function setup()
  selectors.componentSelector:onClick(true, "layerTable")
  timer.performWithDelay(600, function()
    helper.selectLayer(LAYER, CLASS)
    timer.performWithDelay(600, function()
      UI.scene.app:dispatchEvent{name = "editor.selector.selectTool", UI = UI, class = TOOL, isNew = false}
      timer.performWithDelay(800, function() ack("setup") end)
    end)
  end)
end

local function tapProp(panel, name)
  local obj = findObj(panel, name)
  if not obj then ack("missing:"..tostring(name)); return end
  obj:dispatchEvent{name = "tap", target = obj, x = obj.x, y = obj.y}
  timer.performWithDelay(700, function() ack("tapped:"..name) end)
end

local function handle(cmd)
  if cmd == "setup" then setup()
  elseif cmd == "close" then closeAll()
  elseif cmd:match("^prop:") then
    local name = cmd:sub(6)
    local panel = classProps
    if name == "referencePoint" or name == "deltaX" or name == "deltaY" then panel = referencePointPanel
    elseif name == "onComplete" then panel = actionbox end
    tapProp(panel, name)
  else ack("unknown:"..cmd) end
end

local function tick()
  local f = io.open("/tmp/kwik_tour_cmd", "r")
  if not f then return end
  local cmd = (f:read("*a") or ""):gsub("%s+$", ""); f:close(); os.remove("/tmp/kwik_tour_cmd")
  if cmd == "" then return end
  local ok, err = pcall(handle, cmd)
  if not ok then ack("error:"..tostring(err)) end
end

local function waitForUI()
  if bind() then ack("ready"); timer.performWithDelay(600, tick, 0)
  else timer.performWithDelay(500, waitForUI) end
end
timer.performWithDelay(1500, waitForUI)
```

### 3.4 Relaunch the Simulator (one instance only)

```sh
pkill -f "Corona Simulator.*kwik5-sample-books"
cd ~/GitHub/kwik5-sample-books/Solar2D
nohup "/Applications/Corona/Corona Simulator.app/Contents/MacOS/Corona Simulator" \
  -project "$PWD/main.lua" >/tmp/corona-tour.log 2>&1 &
```

The first run writes `ready` to `/tmp/kwik_tour_ack`.

### 3.5 Find the window id (and never guess coordinates)

```sh
cat > /tmp/winlist.swift <<'EOF'
import CoreGraphics
import Foundation
let opts = CGWindowListOption(arrayLiteral: .optionOnScreenOnly, .excludeDesktopElements)
if let list = CGWindowListCopyWindowInfo(opts, kCGNullWindowID) as? [[String: Any]] {
  for w in list {
    let owner = w[kCGWindowOwnerName as String] as? String ?? "?"
    let pid = w[kCGWindowOwnerPID as String] as? Int ?? -1
    let name = w[kCGWindowName as String] as? String ?? ""
    let num = w[kCGWindowNumber as String] as? Int ?? -1
    let b = w[kCGWindowBounds as String] as? [String: Any] ?? [:]
    if owner.lowercased().contains("corona") {
      print("win", num, "pid", pid, "|", owner, "|", name, "|", b["X"] ?? "", b["Y"] ?? "", b["Width"] ?? "", b["Height"] ?? "")
    }
  }
}
EOF
swift /tmp/winlist.swift | grep -i "Kwik Editor"
```

Take the id of the **`Kwik Editor Landscape`** window that belongs to the process you launched.
`CGWindowList` order is front-to-back; if two Simulators are open the click would land in the front
one, so kill any other instance running the same project first.

### 3.6 Drive + capture

```sh
WID=12345   # from 3.5
send() { rm -f /tmp/kwik_tour_ack; printf '%s' "$1" > /tmp/kwik_tour_cmd
  for i in $(seq 1 60); do sleep 0.25; [ -f /tmp/kwik_tour_ack ] && { cat /tmp/kwik_tour_ack; rm -f /tmp/kwik_tour_ack; echo; return; }; done; echo TIMEOUT; }

send setup
screencapture -x -o -l $WID /tmp/s-panel.png
send prop:easing
screencapture -x -o -l $WID /tmp/s-easing.png
send close            # this one may print TIMEOUT although it works; verify visually
send prop:referencePoint
screencapture -x -o -l $WID /tmp/s-ref.png
```

`send close` sometimes executes without writing the ack. Do not retry blindly — take a screenshot and
check the picker is gone (a second `close` is harmless).

### 3.7 Annotate

Use PIL, not hand-placed boxes: find the label rows by scanning the right panel for dark text bands,
then draw a color strip per row and put the tag text in added canvas space on the right.

```python
from PIL import Image, ImageDraw, ImageFont
src = Image.open('/tmp/s-panel.png').convert('RGB'); W, H = src.size
pad = 170
im = Image.new('RGB', (W + pad, H), (24, 24, 24)); im.paste(src, (0, 0))
d = ImageDraw.Draw(im, 'RGBA')
f = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 11)

PICKER=(46,125,50,255); TOGGLE=(21,101,192,255); PLAIN=(140,140,140,255); ACTION=(239,108,0,255)
rows = [("_target",66,PICKER,"_target → layer picker"), ("easing",146,PICKER,"easing → easing picker")]
for name, y, c, tag in rows:                      # y = band centre from the scan
    d.rounded_rectangle([749, y-7, 755, y+7], radius=2, fill=c)
    d.line([755, y, 760, y], fill=c, width=1)
    d.text((W + 8, y - 6), tag, font=f, fill=c)
im.save('/tmp/annotated.png')
```

Row-band scan (run before drawing):

```python
px = im.convert('RGB').load()
band = None
for y in range(40, 620):
    dark = sum(1 for x in range(755, 900) if max(px[x, y]) < 90)
    if dark > 3 and band is None: band = y
    if dark <= 3 and band is not None: print(band, y-1, (band+y-1)//2); band = None
```

The `onComplete` bar and the From A/To B labels are white-on-dark, so the scan misses them; read their
`y` from a cropped screenshot (multiply crop-relative pixels by the resize factor).

### 3.8 Copy into the docs and verify

```sh
D=~/GitHub/kwik5-document/content/kwik_editor/components/property-pickers/img
cp /tmp/annotated.png "$D/<page>-editor.png"
cp /tmp/s-easing.png "$D/<page>-easing-picker.png"
curl -s -o /dev/null -w "%{http_code}\n" \
  http://localhost:1313/kwik_editor/components/property-pickers/img/<page>-editor.png
```

### 3.9 Clean up (always)

```sh
cd ~/GitHub/kwik5-sample-books
cp /tmp/main.lua.orig Solar2D/main.lua
rm -f Solar2D/tour_doc.lua
rm -f /tmp/kwik_tour_cmd /tmp/kwik_tour_ack
but status        # must show no changes in the sample-books repo
```

Relaunch the Simulator on the restored `main.lua` (`book` / `landscape`) so the operator is not left on
the tour build. Do not commit sample-book edits.

## 4. Page conventions

- One chapter at `content/kwik_editor/components/property-pickers/`; front matter
  `title/chapter: true/weight: 8`.
- Images: `cp` PNG into `img/`, reference with raw HTML:
  `<img src="./img/x.png" width="960" class="popup-image">` (annotated overview 1130 wide).
- Keep the **full handler table** in `_index.md`; per-class pages should only add the class-specific
  rows, the walkthrough, and picker screenshots.
- Handler descriptions must match §2 code, not the UI impression. If a handler is unused, say so.
- Every claim about "where used" needs one grep in `kwik/editor` — scope it:
  `rg -n '"easing"' kwik/editor`.
- Build check: `cd ~/GitHub/kwik5-document && hugo --minify --destination /tmp/kwikdocs-build`
  (page count grows by one per chapter; errors are fatal).
- No `grep -r` over `~/GitHub`; it hangs. Use `rg` with a path.

## 5. TODO inventory

Sample pages are under `kwik5-sample-books/Solar2D/App/<book>/`. Set `env.book` / `env.page`, then
adjust `LAYER, CLASS, TOOL` in the tour.

| # | Book / page | Panel(s) to document | Handler keys to exercise | Status |
| --- | --- | --- | --- | --- |
| 1 | `animation` / `blink` | class props, reference point, onComplete, From A/To B | `layer`, `easing`, `referencePoint`, `action`, `boolean` | **done** |
| 2 | `animation` / `filter` | `filterProps` (`_effect`, `_type`, `imageFile`, `imageFolder`) | `filters`, `imageFile`, `url` | todo |
| 3 | `animation` / `path` | class props + `pathProps` (`_filename`, `closed`, `newAngle`, …) | `url` (json file dialog), `layer` | todo |
| 4 | `animation` / `linear` `pulse` `rotation` `tremble` `bounce` `switch` | class props + From A/To B + point draggers | mostly `easing`/`boolean`; note `posXY` is not used here (A/B are dragged) | todo (one page can cover the family) |
| 5 | `replacement` / `sprite` | sprite class props (`_filename`, `sheetInfo`, `numFrames`, sheet size) | `url`, `layer`, `numFrames` | todo |
| 6 | `replacement` / `video` `audio` | `url` | `url` (asset table, no file dialog) | todo |
| 7 | `replacement` / `mask` `dropArea` | layer-valued props | `layer` | todo |
| 8 | `replacement` / `particles` | particles class props | `easing`, `url` | todo |
| 9 | `replacement` / `text` `vector` `image` `map` | colors, images | `color` (incl. double-tap eyedropper), `imageFile` | todo |
| 10 | `layer` / `properties` | layer props panel | `color`, `anchor`, `valuePopup`, `attachToEdge`, `layer` | todo |
| 11 | `physics` / `basic` `distance` `rope` … | physics class props, joints | `posXY`, `layer` (`_body`, `_bodyA`, `_bodyB`) | todo |
| 12 | `page` / `audio` `group` `timer` `variable` | page/component tables | `group`, `variable` (via action command props) | todo |
| 13 | action editor (any page) | `actionCommandPropsTable` | `action` (`onTap`, `onMoved`, `onCollision`…), `audio`, `group`, `timer`, `variable`, `pageName`, `pageEffect`, `valueType` | todo |
| 14 | `shape` / `rect` `ellipse` `text` `image` | shape class props | see #9; `jsonSelector` is not a handler (shape editor flow) | todo |
| 15 | `interaction` / `button` `drag` `canvas` … | interaction class props | `action` callbacks, `valuePopup` | todo |

Cross-cutting notes for the remaining pages:

- **`color`**: single tap = `colorPicker`; **double tap** = eyedropper. Both write `obj.field.text`;
  the fill preview only happens when `enableFillColor` is true (disabled by the animation controller).
- **`anchor`** (`anchorX`/`anchorY`) and **`valuePopup`** are easiest to show on `layer/properties`,
  not on animation.
- **`attachToEdge`** only appears where a responsive prop exists; find one with
  `rg -n 'attachToEdge' kwik5-sample-books/Solar2D/App`.
- **`boundaries`** has no prop today; keep it in the table as reserved, do not invent a screenshot.
- `name`, `confirmation`, `jsonSelector` pickers are not reached through `M.handler`; document them in
  one short "pickers outside the handler table" subsection (already present in `_index.md`).

## 6. Gotchas (learned the hard way)

- **Do not use `kwik editor screenshot`** for these docs: the route is `display.captureScreen`, so it
  captures only the GL stage — 480×295, no native text fields, values blank. Window `screencapture -l`
  is the only capture that includes the fields.
- `display.save` has the same native-object blind spot for the same reason.
- The Simulator is effectively single-instance; launching a second copy can steal focus and your
  `cliclick`/`screencapture` lands in the wrong window. `pkill` the project first.
- The window title can stay `Kwik Editor Landscape - 590x960` even when the skin is different; trust
  `CGWindowList` bounds, not the title.
- Tapping a boolean (e.g. `autoPlay`) mutates the panel value, so take the "clean overview" screenshot
  **before** clicking any toggles, or reset the value.
- `.kwik/project.json` is what makes a folder a kwik project to the CLI. kwik5-sample-books does not
  have one; a temporary minimal `{"manifestVersion":2}` at the repo root makes `kwik editor state` /
  `select-book` / `select-page` work. Delete it afterwards.
- Live CLI needs `env.props.httpServer = true`; the sample ships `false`.
- The repo `kwik5-document` may show pre-existing staged deletions in plain `git status`; `but status`
  is the reliable view there. Do not "fix" them.

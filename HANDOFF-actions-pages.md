# HANDOFF — action reference pages (`content/kwik_editor/actions/`)

Status: **task 1 (coverage inventory) done, reported, waiting for the operator's go.**
Nothing under `content/` has been written or moved for this goal yet. This file is outside
`content/`, so Hugo does not publish it.

---

## 1. Objective

Give **every action command** in the Kwik editor a reference page under
`content/kwik_editor/actions/`, each with

* a **screenshot of its actionCommand props panel**, and
* a **short description** built from `model.lua`, `pageX/actionX.lua` and
  `kwik/commands/kwik/*Action.lua`.

The tree was just reorganised to mirror `M.menu`; it is **already on disk, uncommitted, and
must not be restructured again**:

```
actions/{Animation,Audio,Image,Layer,Page,Controls,Interactions,Replacements,physics}/
actions/Controls/{action,code,condition,language,timer}/
actions/Interactions/{button,canvas,monetization}/
actions/Replacements/{countdown,filter,multipliers,particles,sprite,video,web}/
```

Page format follows `actions/Page/auto_play.md` — front matter (`title`, `weight`), the
command name as a heading line, what it does, `Parameters are:` list, then the screenshot
shortcode. **Format only**: see §7, that page's claims predate the catalogue correction.

Deliberately **not** to be created: `random`, `app` (commented out in `M.menu`); the old
`common/` folder lives at `/tmp/kwik5-common-removed` and must not be recreated.

---

## 2. Where things are

| what | path |
|---|---|
| docs repo (edit here only) | `~/GitHub/kwik5-document` — **GitButler-managed** (`but`, never raw git; do not commit until told) |
| catalogue of truth | `~/GitHub/kwik5-plugin/resources/template/commands/model.lua` (branch `fix/catalog-matches-template`, PR #50) |
| renderer | `~/GitHub/kwik5-plugin/resources/template/commands/pageX/actionX.lua` |
| implementations | `~/GitHub/kwik5-plugin/kwik/commands/kwik/*Action.lua` (source, readable) |
| editor catalog | `~/GitHub/kwik5-plugin/kwik/editor/action/_model.lua` |
| sample project behind the screenshots | `~/GitHub/kwik5-sample-actions` (**read only** for this goal) — its `Solar2D/lua_modules/kwiksher` symlinks to the plugin checkout |
| CLI | `~/GitHub/kwik5-CLI/kwik` — **0.2.4**, `3a08657` (PR #43, D14 command surfaces) |
| link baseline | `scripts/check-docs.py`, `scripts/link-baseline.txt` (`--write-baseline` to regenerate) |
| Hugo | one server on **:1313** only |

Repo state at handoff (`but status`): the restructure is uncommitted — `_index.md` per
category/class, the pages, `img/` per category, plus `auto_play.md` modified and two images
added (`Page/img/auto_play-action-props.png`, `Page/img/auto_play-props-table.png`). Nothing
of this goal has been written yet.

---

## 3. Reading the catalogue

`model.lua` is Lua 5.1 (`goto` is used as a key) — Lua ≥5.2 refuses it. This prints
category, class, and every command:

```lua
-- lua /tmp/inv.lua   (run from ~/GitHub/kwik5-plugin)
local path = "resources/template/commands/model.lua"
local src = assert(io.open(path)):read("*a")
src = src:gsub("goto%s*=", '["goto"] =')
local M = assert((loadstring or load)(src, "@" .. path))()
local function sorted(t) local o={} for k in pairs(t) do o[#o+1]=k end table.sort(o) return o end
for _, row in ipairs(M.menu) do
  local classes = {}
  if row.commandClass then classes[#classes+1] = row.commandClass end
  for _, ch in ipairs(row.children or {}) do
    if ch.commandClass then classes[#classes+1] = ch.commandClass end
  end
  for _, cls in ipairs(classes) do
    local cmds = M.commands[cls]
    print(string.format("%s|%s|%s", row.name, cls,
      cmds and table.concat(sorted(cmds), ",") or "(no M.commands entry)"))
  end
end
```

Result: **23 classes, 74 commands**. `Replacements/readme` is in `M.menu` but has no
`M.commands` entry, so it has nothing to document. `purchase` (`buy`, `restore`) exists in
`M.commands` but is **commented out of `M.menu`**, so it is outside the 74 — see §6.

---

## 4. Coverage inventory (task 1, done)

Legend: `✓` page in the right folder · `✓*` page exists in a *sibling class* folder ·
`✗` missing, folder exists · `—` missing, no folder.

```
Animation/animation (5)      pause ✓ · play ✓ · playRandom ✓(random.md) · playSequential ✗ · resume ✓
Audio/audio (11)             fade ✗ · fadeOut ✗ · muteUnmute ✓ · pause ✓ · play ✓ · record ✓(record_audio)
                             · resume ✓ · rewind ✓ · setMasterVolume ✗ · setVolume ✓(set_volume) · stop ✓
Image/image (1)              edit ✓(edit_image)
Layer/layer (2)              frontBack ✓(front_back) · showHide ✓(show_hide)
Page/page (4)                autoPlay ✓ · gotoPage ✓(go_to_page) · reload ✓(reload_page)
                             · showHideNavigation ✓(show_hide_navigation)
Controls/action (3)          play ✓(play_action) · playRandom ✓(play_random) · playSequential ✗
Controls/condition (6)       __if ✓(if) · __if_ ✗ · _else ✓(else) · _elseif ✗ · _elseif_ ✗ · _end ✓(end_if)
Controls/loop (5)            _for_next — · _for_pairs — · _repeat — · _until — · _while —
Controls/externalcode (1)    code ✓(code/external_code)
Controls/language (1)        set ✓(set_language)
Controls/timer (4)           cancel ✓ · create ✓ · pause ✓ · resume ✓
Controls/variable (2)        editVar ✓*(code/edit_variable) · restartTrackVars ✓*(code/restart_track_variable)
Interactions/button (1)      onOff ✓(enable_disable_button)
Interactions/canvas (4)      brush ✓(brush_color.md + brush_size.md) · erase ✓(erase_canvas) · redo ✓ · undo ✓
Interactions/screenshot (1)  take ✓*(canvas/take_screen_shot)
Replacements/countdown (3)   play ✓ · reset ✗ · stop ✗
Replacements/filter (4)      cancel ✓ · pause ✓ · play ✓ · resume ✓
Replacements/multiplier (2)  play ✓ · stop ✓   (folder is `multipliers/`)
Replacements/particles (2)   play ✓ · stop ✓
Replacements/sprite (2)      pause ✓ · play ✓
Replacements/video (6)       muteUnmute ✗ · pause ✓ · play ✓ · resume ✗ · rewind ✓ · seek ✗
Replacements/web (1)         goto ✓(go_to_url)
Replacements/readme (0)      — nothing to write
Physics/physics (3)          applyForce ✓(apply_force) · gravity ✓(invert_gravity) · setBodyType ✓(body_type)
```

**Counts: 74 commands → 53 right folder · 3 in a sibling class folder · 13 missing (folder
exists) · 5 missing (no folder) · 0 for `readme`.**

* 13 missing with a folder: `animation.playSequential`, `audio.fade`, `audio.fadeOut`,
  `audio.setMasterVolume`, `action.playSequential`, `condition.__if_`,
  `condition._elseif`, `condition._elseif_`, `countdown.reset`, `countdown.stop`,
  `video.resume`, `video.muteUnmute`, `video.seek`.
* 5 missing with no folder: the five `loop` commands (`Controls/loop/` does not exist).
* 3 in the wrong place: `variable.editVar` and `variable.restartTrackVars` sit in
  `Controls/code/`; `screenshot.take` sits in `Interactions/canvas/`.
* Pages that document nothing in the catalogue (leave or merge, do not delete silently):
  `Audio/play_read_to_me.md`, `Audio/play_sync.md`, `Audio/read_to_me.md`,
  `Interactions/monetization/buy_product.md`, `Interactions/monetization/restore_product.md`.

Planned delta (not done): **13 new pages**, **3 moves** (`variable` ×2 → new
`Controls/variable/`, `screenshot` → new `Interactions/screenshot/`), 2 new `_index.md`,
plus whatever the operator decides about the orphan pages and the split `brush` pair.

---

## 5. Description sources, and the disagreements to state (task 3)

Use all three, and say which a sentence comes from:

1. `model.lua` — declared parameters and defaults, per class/command.
2. `pageX/actionX.lua` — the `{{placeholders}}` the renderer actually substitutes (this is
   what the props panel ends up showing).
3. `kwik/commands/kwik/*Action.lua` — the method that runs, its argument order, and whether
   the object it is handed is the right one.

Where catalogue and template disagree, **say so in the page** and cite the file. Known
divergences (as of PR #50):

* `page.autoPlay` — catalogue `effect/delay/duration`, `pageAction.lua:6` turns `duration`
  into the runtime's `options.time`; the older `time` key is gone. Pages written before
  this (including `auto_play.md`) still say `time` only.
* `audio.record` — catalogue `filename/alpha/autoPlay/volume/listener`; the template also
  does `obj = UI.audios["{{target}}"]`, and the catalogue declares **no** `target`, so the
  rendered action can never name an audio.
* `loop._for_next` / `_for_pairs` — `i_exp/v_exp/t_exp` and `k_exp/v_exp/t_exp` (were a
  single `condition`).
* `timer.create` — `autoPlay` (was `autoStart`); the timer it creates is registered as
  `UI.timers[name]`, and the other timer actions must target that same name.
* `action.play` — `_target` (was `name`).
* `canvas.brush` — catalogue declares `color`/`size` as bare `NIL` (real keys, `pairs()`
  drops them); the renderer emits `AC.Canvas:brushColor(obj, unpack({{color}}))` and
  `AC.Canvas:brushSize(obj, {{size}})`, with `obj = UI.sceneGroup[UI.canvas]` — `UI.canvas`
  is nil at runtime, and executing `brush` **terminates the Simulator**
  (`__NSCFConstantString`). Screenshot the panel, never run the command.
* `particles.play/stop` — `particleAction.lua:8/12` call `obj:start()` / `obj:stop()`, but
  `layer_particles.lua` creates the emitter with `display.newEmitter` and never registers
  it in the scene group, so `obj` is a display object.
* Runtime defects still open, verbatim, are collected on
  **Kwik-Dev/kwik5-plugin#44**: `animationAction.lua:4` (`anim:pause()`),
  `pageAction.lua:31` (nil global `app` with `canvas = true`), `languageAction`'s bare
  `page_reload` scene, `variableAction`'s `contoller.Application`, `countdownAction.lua:16`
  (`".layers,"` comma), `particleAction` (above). Catalogue-vs-template tracking is
  **kwik5-plugin#49**.

Do not invent parameters. If the catalogue declares something the renderer ignores, or the
renderer substitutes something the catalogue does not declare, the page says that.

---

## 6. Decisions waiting on the operator

1. **`purchase`** — pages exist (`Interactions/monetization/buy_product.md`,
   `restore_product.md`) for a class the menu hides. Keep as-is and note it, or drop them?
2. **`canvas.brush`** — one command, two pages (`brush_color`, `brush_size`). Merge into one
   `brush.md`, or leave the pair?
3. **Orphan pages** (`Audio/play_read_to_me`, `play_sync`, `read_to_me`) — keep as prose,
   or fold into the `play` page?
4. **`physics` category** — menu says `Physics`, folder is lowercase `physics/`. Confirm
   before any rename.

---

## 7. `auto_play.md` is a **format** reference, not a content one

Copy its shape (`title`/`weight` front matter, one-line summary, `Parameters are:` bullets,
`{{<img src="img/…" width="600">}}`, then the explanation). Do **not** copy its claims:
it was written before the catalogue correction, so it still presents `time = 10` as the
only parameter and its props-table caption describes four rows
(`delay`, `duration`, `effect`, `time`) from a model generated against the *old* catalogue.
After the correction the stored action is:

```json
{"actions":[{"command":"page.autoPlay","params":{"delay":0,"duration":10,"effect":0}}],"name":"autoPlay"}
```

Also from that page, still true and worth reusing: the props panel for an existing action
shows a title and nothing else when the props list was never published
(`actionCommandPropsTable.lua:create` renders `model.properties`; `selectActionCommand.lua`
fills it; `actionTableListener.lua:66-75` only dispatches after a real row click), and rows
carry **names only** — the value field is created inside a commented-out branch
(`actionCommandPropsTable.lua:120-133`), so values live in
`models/<page>/commands/<action>.json`.

---

## 8. Screenshot procedure (task 4)

The editor must be running on `~/GitHub/kwik5-sample-actions` (its `lua_modules/kwiksher`
symlinks to the plugin checkout, so the editor loads that branch). Then:

```bash
kwik editor select --action <action> --edit                    # opens the action editor + panel
kwik editor select --table commandView --class <Category>       # expand a category
kwik editor select --table commandView --class <Command>
```

Window capture by id (never `kwik screenshot`, it returns a stale frame; never composited
or hand-edited):

```bash
# window id: small Swift over CGWindowListCopyWindowInfo
cat > /tmp/winid.swift <<'SWIFT'
import CoreGraphics
let list = CGWindowListCopyWindowInfo([.optionOnScreenOnly], kCGNullWindowID) as! [[String: Any]]
for w in list where (w[kCGWindowOwnerName as String] as? String) == "Corona Simulator" {
    print(w[kCGWindowNumber as String]!, w[kCGWindowBounds as String]!)
}
SWIFT
swift /tmp/winid.swift          # verified: prints e.g. "34106 { Height = 622; Width = 960; … }"
screencapture -x -o -l <windowid> content/kwik_editor/actions/<Category>/<class>/img/<name>.png
```

* Images live in `actions/<Category>/<class>/img/` (a flat category may use
  `actions/<Category>/img/`); `img/` dirs already exist in 20 places.
* **Descriptive filenames only** — the operator rejected date-stamped names.
* Reference with `{{<img src="img/<name>.png" width="600">}}`.
* Fallback if the id route misfires: get the bounds and capture the rectangle —
  `osascript -e 'tell application "System Events" to tell process "Corona Simulator" to get
  {position of window 1, size of window 1}'` → `screencapture -x -R"x,y,w,h" out.png`
  (this is how the two `Page/img/auto_play-*.png` images were taken). Remember to
  `osascript -e 'tell application "Corona Simulator" to activate'` first, otherwise the
  capture shows whatever is on top.
* Quit the editor with `osascript -e 'tell application "Corona Simulator" to quit'`, never
  `pkill`: SIGTERM arms macOS's "unexpectedly quit, reopen windows?" modal and the next
  launch stalls behind it (if it appears: `defaults write com.coronalabs.Corona_Simulator
  ApplePersistenceIgnoreState -bool YES`).
* Watch for: `Interactions/canvas` — selecting is fine, **executing** `brush` kills the
  runtime. Capture the panel, do not trigger the action.

---

## 9. Verification before reporting (task 5)

```bash
cd ~/GitHub/kwik5-document
hugo --quiet                                     # no errors
# 200 for every touched page at its new URL, and every image
curl -s -o /dev/null -w "%{http_code} %{url_effective}\n" http://localhost:1313/kwik_editor/actions/<Category>/<class>/<page>/
curl -s -o /dev/null -w "%{http_code}\n" http://localhost:1313/kwik_editor/actions/<Category>/<class>/img/<name>.png
scripts/check-docs.py                            # then: scripts/check-docs.py --write-baseline
```

Every page URL gained a path segment in the restructure, so the baseline
(`scripts/link-baseline.txt`) must be regenerated **once the moves settle**, and the diff
reviewed — it should shrink as links are fixed, not grow.

Report: page count before/after, the coverage table again with the new state, every URL
checked, and any command whose screenshot could not be taken, with the reason.

---

## 10. Order of work

1. Operator's answers to §6.
2. Create the 13 missing pages, in the right folders.
3. Move `variable` ×2 and `screenshot` ×1 into their own folders; add the two `_index.md`
   files with `title`/`weight` matching the neighbours (weights run 10, 20, 30 … 170).
4. Write each page from the three sources; state disagreements inline.
5. Screenshot each command's props panel; wire the image into the page.
6. `hugo --quiet`, URL checks, baseline regeneration.
7. Report; commit only when told (`but commit …`, never raw git).

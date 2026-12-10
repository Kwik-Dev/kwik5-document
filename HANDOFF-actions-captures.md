# HANDOFF — action command pages and props captures

Supersedes `HANDOFF-actions-pages.md` (written before the tree restructure and before the CLI
could address an actionCommand row). Read this one.

Status at handoff: **the writing is done and the captures are done; what is left is a
re-capture pass, five pages that cannot be captured, and the commit.** Nothing is committed.

---

## 1. Where things stand (measured at handoff)

| | |
|---|---|
| catalogue | `kwik5-plugin/resources/template/commands/model.lua` — `M.menu` → `M.commands`: **23 classes, 74 commands** (`Replacements/readme` declares none) |
| docs tree | `content/kwik_editor/actions/` — **108 `.md`** = 80 pages + 28 `_index.md` |
| pages in the right folder | **74 / 74** catalogue commands (`python3 scripts/action-pages.py coverage`) |
| pages total | 80 = 74 + 5 documenting retired/unlisted commands + `canvas.brush`'s second page |
| captures | **75** pages carry `img/<slug>-props.png`; **76** `*-props.png` on disk |
| images | 165 files under `actions/**/img/` (legacy `snapshot NNNN.jpg` kept where no capture exists) |
| front matter | every page **and** every `_index.md` carries a one-line `summary:` |
| build | `hugo --quiet` → exit 0 |
| links | `scripts/check-docs.py` → ok, **141** baselined lines |
| repo | uncommitted (`but status`), no commits made |

Reproduce the coverage table with:

```bash
cd ~/GitHub/kwik5-document && python3 scripts/action-pages.py coverage
```

---

## 2. Environment a new session must re-establish

The CLI and plugin features this depends on are on **local branches, not merged** — verify
before any batch, and rebuild the CLI (the binary is not durable):

```bash
# CLI: needs feat/45-actioncommand-cli (select --action <name> --index <n>)
cd ~/GitHub/kwik5-CLI && git branch --show-current        # expect feat/45-actioncommand-cli
go build -o /tmp/kwik-45 ./cmd/kwik                       # /tmp/kwik-45 is NOT durable
/tmp/kwik-45 version

# plugin: needs feat/45-actioncommand-select applied, including c294db2
#         ("collapse a duplicated _target row in the props table")
cd ~/GitHub/kwik5-plugin && git log --oneline -3 && but status | head -6

# the running editor loads it through the symlink:
ls -la ~/GitHub/kwik5-sample-actions/Solar2D/lua_modules/kwiksher   # -> ~/GitHub/kwik5-plugin
```

If either checkout has moved, re-verify one command before a batch (see §4).

---

## 3. The capture route — and the two that are forbidden

**Verified working** (after `c294db2`, so the duplicated `_target` row is gone):

```bash
kwik editor select --action <actionName> --edit        # opens the action editor on the STORED model
kwik editor select --action <actionName> --index <n>   # publishes that actionCommand's props
screencapture -x -o -l <windowid>                      # the editor window
```

`--index <n>` is 1-based inside the action's own command list. Every sample action here has
exactly one actionCommand, so `--index 1` was correct for all 74; an out-of-range answer is
`"<action> has N actionCommand(s); index N is a miss"` — a real diagnosis, so re-read the
action's JSON rather than retry.

**Forbidden as a source of properties:** `commandView` and `commandbox`. Both dispatch
`editor.action.selectActionCommand` with `isNew = true` (`commandboxListener.lua:63-92`,
`controller/index.lua:48-60`), so they render `model.lua`'s **catalogue defaults**, not the
stored model — that is exactly the inconsistency `kwik5-plugin#49` documents. A capture taken
there would bake the wrong parameter list into every page.

Sanity check that the panel is the stored model, not the catalogue: `page.autoPlay` must show
`delay / duration / effect` (three rows, no `time`), and `animation.play` must show exactly one
`_target` row with a value.

The row may not be highlighted in the command list; the endpoint reports that in `warnings`
and the panel is still correct. Do not treat that as a failed capture.

---

## 4. Tooling

`scripts/action-pages.py` (checked in here) does both halves:

```bash
python3 scripts/action-pages.py coverage                     # inventory, read only
python3 scripts/action-pages.py capture --kwik /tmp/kwik-45 --force animation audio page
python3 scripts/action-pages.py capture --kwik /tmp/kwik-45   # skips pages that already have an image
```

- It reads the catalogue itself (`lua -` with the `goto`→`["goto"]` rewrite, because the file is
  Lua 5.1 and `goto` is a keyword from 5.2 on).
- It sets `env.book` / `env.page` in `~/GitHub/kwik5-sample-actions/Solar2D/main.lua` per class,
  launches with `kwik run . --http-server`, and **restores `main.lua` from a backup in a
  `finally` block** — always check `git status` in the sample repo afterwards.
- It quits the Simulator with `osascript … quit`, never `pkill`: SIGTERM arms macOS's
  "unexpectedly quit, reopen windows?" modal and the next launch stalls behind it. If that
  modal ever appears: `defaults write com.coronalabs.Corona_Simulator ApplePersistenceIgnoreState -bool YES`.
- Chunk the classes (3–7 per invocation) with a `timeout`; a 24-class run in one go gets cut off
  mid-way. The script is resumable and skips existing images unless `--force`.
- Window id: the script writes a small Swift `CGWindowListCopyWindowInfo` snippet to
  `/tmp/winid.swift` (verified: prints e.g. `34106` for the 960×622 editor window).

Images: `content/kwik_editor/actions/<Category>/<class>/img/<page-slug>-props.png`, referenced
as `{{<img src="img/<page-slug>-props.png" width="600">}}`. **Descriptive filenames only** —
date-stamped names were rejected.

---

## 5. Page shape and rules

Front matter is `title`, `weight`, `summary` (one line, required — Hugo's auto-summary aborts
the whole rebuild with `slice bounds out of range` in the theme's `meta.html` on short
bodies). Weights are 10, 20, 30 … inside a class; class sections are 10 … 170 within a
category.

Body: the command name as a line, one sentence on what it does, `Parameters are:` bullets,
then `How it runs:` citing the implementation, then the screenshot. Descriptions come from
**three sources, cited**: `model.lua` (declared parameters/defaults), `pageX/actionX.lua` (the
placeholders actually substituted), `kwik/commands/kwik/*Action.lua` (the method and its
argument order) — plus the stored
`Solar2D/App/<Book>/models/<page>/commands/<action>.json` when documenting the sample.

Divergences that must stay documented rather than smoothed over (all currently stated in the
pages):

| command | divergence |
|---|---|
| `page.autoPlay` | catalogue `effect/delay/duration`; `pageAction.lua:6` derives `options.time` from `duration`. No `time` in the catalogue. |
| `page.reload` | `canvas = true` default reaches `pageAction.lua:31`, which touches a nil global `app` — only `false` runs (kwik5-plugin#44). |
| `page.showHideNavigation` | declares no params; template emits `{{target}}`, method takes none; needs module-level `show`/`hide` on `custom/components/page_navigation.lua`. |
| `audio.record` | template looks up `UI.audios["{{target}}"]` for a `target` the catalogue does not declare; method takes 5 args, template passes 6. |
| `audio.setMasterVolume` | same undeclared `{{target}}` lookup. |
| `audio.fade` / `fadeOut` | `duration`/`volume` declared as strings; runtime multiplies/passes them as numbers. |
| `action.play` | catalogue `_target`; template substitutes `{{target}}`. |
| `canvas.brush` | `color`/`size` declared as bare `NIL` (real keys, hidden from `pairs()`); `obj = UI.sceneGroup[UI.canvas]` and `UI.canvas` is nil, and executing the command terminates the runtime. |
| `particles.play/stop` | emitter is created by `layer_particles.lua` but never registered, so `UI.sceneGroup[target]` is not the emitter (#44). |
| `multiplier.*`, `countdown.*` | address `UI.timers["<target>__multiplierN"]` / `"<target>__counter"` — the class must have registered them. |

---

## 6. What is left

1. **Re-capture pass.** All 74 were captured *after* `c294db2`, but a new session should confirm
   the panel still shows one `_target` row (§3 sanity check) and retake with `--force` if a page
   looks stale. 41 models carry both `_target` and `target`, so any capture taken before the fix
   shows a duplicate row.
2. **Five pages cannot be captured** and carry a note instead — do not invent images:
   - `Audio/play_sync.md`, `Audio/play_read_to_me.md`, `Audio/read_to_me.md` — commands are not
     in `M.commands.audio` (retired; note at the top of each page).
   - `Interactions/monetization/buy_product.md`, `restore_product.md` — `purchase` is
     commented out of `M.menu`, so its actions never reach the panel.
3. **Commit** — only when the operator says so, with `but` (never raw git). The docs repo has the
   whole restructure, 80 pages, 76 props captures, three new `_index.md`, the regenerated
   `scripts/link-baseline.txt` and this handoff uncommitted.
4. **Out of scope but recorded:** `Scripts/gen-actions.lua` in `kwik5-sample-actions` still writes
   an empty `_target` beside a set `target` (41 models). The panel now collapses the pair, but
   the key nothing reads remains. That repo is read-only for this work.
5. **Open questions for the operator:** whether the three retired Audio pages stay, whether
   `purchase`'s two pages stay under `Interactions/monetization/` (a folder the menu does not
   describe), and whether `canvas.brush` keeps two pages (`brush_color`, `brush_size`).

---

## 7. Verification before reporting

```bash
cd ~/GitHub/kwik5-document
hugo --quiet                                        # exit 0, no warnings
python3 scripts/action-pages.py coverage            # 74/74, prints pages on disk
scripts/check-docs.py                               # ok … baselined
# every page and image returns 200 on :1313 (one server only)
```

The URL check used at handoff walked all 108 `.md` and 165 images: **all 200**. Every page URL
gained a path segment in the restructure, so if pages move again regenerate the baseline with
`scripts/check-docs.py --write-baseline` and review the diff (it should shrink, not grow).

---

## 8. Hard rules

- `~/GitHub/kwik5-document` is the only repo to edit; commit with `but`, never raw git, and do
  not commit until the operator says so.
- `kwik5-plugin` and `kwik5-sample-actions` are **read only**. The capture tool temporarily edits
  `env.book`/`env.page` in the sample's `main.lua` and restores it; verify `git status` is clean
  afterwards. A stray click on the editor's **Save** once rewrote `Page/page.lua`, its
  `autoPlay.lua`, the model JSON and created `models/page/index.json` — all reverted, but it
  shows the editor writes to that project: never probe blindly, and check `git status` after
  every run.
- Hugo on **:1313 only**, one server.
- Quit the Simulator with `osascript -e 'tell application "Corona Simulator" to quit'`.
- No invented parameters, no composited images, no create-flow panels presented as properties.

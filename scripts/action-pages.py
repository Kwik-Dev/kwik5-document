#!/usr/bin/env python3
"""Inventory the action pages, and capture each command's actionCommand props panel.

    scripts/action-pages.py coverage            # what exists vs model.lua (read only)
    scripts/action-pages.py capture [--force] [class ...]
    scripts/action-pages.py capture --only-missing

The capture route is the *existing action*, never the create flow:

    kwik editor select --action <name> --edit        # opens the action editor on the stored model
    kwik editor select --action <name> --index <n>   # publishes that actionCommand's props
    screencapture -x -o -l <windowid>               # the editor window

`commandView` and `commandbox` are the CREATE flow (they dispatch
`editor.action.selectActionCommand` with `isNew = true`) and render `model.lua`'s catalogue
defaults, not the stored model — never use them as a source for a page.

Requires: kwik5-CLI on branch `feat/45-actioncommand-cli` (build it first), kwik5-plugin with
`feat/45-actioncommand-select` applied (the sample project's `Solar2D/lua_modules/kwiksher`
symlinks there), and a running Simulator launched with `kwik run . --http-server`.
"""
import json
import pathlib
import re
import subprocess
import sys
import time

HOME = pathlib.Path.home()
SAMPLE = HOME / "GitHub/kwik5-sample-actions"
DOCS = HOME / "GitHub/kwik5-document/content/kwik_editor/actions"
PLUGIN = HOME / "GitHub/kwik5-plugin"
LUA = """local path = "resources/template/commands/model.lua"
local src = assert(io.open(path)):read("*a")
src = src:gsub("goto%s*=", '["goto"] =')            -- `goto` is a key here, a keyword from 5.2
local M = assert((loadstring or load)(src, "@model"))()
local function sorted(t) local o = {} for k in pairs(t) do o[#o+1] = k end table.sort(o) return o end
for _, row in ipairs(M.menu) do
  if row.commandClass then
    local c = M.commands[row.commandClass]
    print(table.concat({row.name, row.name, row.commandClass, c and table.concat(sorted(c), ",") or ""}, "|"))
  else
    -- a menu row without a commandClass is a category: it has no entries of its own,
    -- it expands its children in place (commandViewHandler). Printed so the surface
    -- capture knows the row exists; `cmds` stays empty.
    print(table.concat({row.name, row.name, "", ""}, "|"))
    for _, ch in ipairs(row.children or {}) do
      if ch.commandClass then
        local c = M.commands[ch.commandClass]
        print(table.concat({row.name, ch.name, ch.commandClass, c and table.concat(sorted(c), ",") or ""}, "|"))
      end
    end
  end
end
"""

# class -> (book, page hosting its commands, docs folder under content/kwik_editor/actions)
HOST = {
    "animation": ("Animation", "animation", "Animation"),
    "audio": ("Audio", "audio", "Audio"),
    "image": ("Image", "image", "Image"),
    "layer": ("Layer", "layer", "Layer"),
    "page": ("Page", "page", "Page"),
    "action": ("Controls", "action", "Controls/action"),
    "condition": ("Controls", "condition", "Controls/condition"),
    "loop": ("Controls", "loop", "Controls/loop"),
    "externalcode": ("Controls", "externalcode", "Controls/code"),
    "language": ("Controls", "language", "Controls/language"),
    "timer": ("Controls", "timer", "Controls/timer"),
    "variable": ("Controls", "variable", "Controls/variable"),
    "button": ("Interactions", "button", "Interactions/button"),
    "canvas": ("Interactions", "canvas", "Interactions/canvas"),
    "screenshot": ("Interactions", "screenshot", "Interactions/screenshot"),
    "countdown": ("Replacements", "countdown", "Replacements/countdown"),
    "filter": ("Replacements", "filter", "Replacements/filter"),
    "multiplier": ("Replacements", "multiplier", "Replacements/multipliers"),
    "particles": ("Replacements", "particles", "Replacements/particles"),
    "sprite": ("Replacements", "sprite", "Replacements/sprite"),
    "video": ("Replacements", "video", "Replacements/video"),
    "web": ("Replacements", "web", "Replacements/web"),
    "physics": ("Physics", "physics", "physics"),
}

# page file per command where the slug is not the command name
PAGE = {
    ("animation", "playRandom"): "random.md", ("animation", "playSequential"): "play_sequential.md",
    ("audio", "setVolume"): "set_volume.md", ("audio", "record"): "record_audio.md",
    ("audio", "muteUnmute"): "mute_unmute.md", ("audio", "fade"): "fade.md",
    ("audio", "fadeOut"): "fade_out.md", ("audio", "setMasterVolume"): "set_master_volume.md",
    ("action", "play"): "play_action.md", ("action", "playRandom"): "play_random.md",
    ("action", "playSequential"): "play_sequential.md",
    ("condition", "__if"): "if.md", ("condition", "__if_"): "if_expression.md",
    ("condition", "_else"): "else.md", ("condition", "_elseif"): "elseif.md",
    ("condition", "_elseif_"): "elseif_expression.md", ("condition", "_end"): "end_if.md",
    ("loop", "_while"): "while.md", ("loop", "_for_next"): "for_next.md",
    ("loop", "_for_pairs"): "for_pairs.md", ("loop", "_repeat"): "repeat.md",
    ("loop", "_until"): "until.md",
    ("externalcode", "code"): "external_code.md",
    ("variable", "editVar"): "edit_variable.md",
    ("variable", "restartTrackVars"): "restart_track_variable.md",
    ("button", "onOff"): "enable_disable_button.md",
    ("canvas", "brush"): "brush_color.md", ("canvas", "erase"): "erase_canvas.md",
    ("canvas", "redo"): "redo.md", ("canvas", "undo"): "undo.md",
    ("screenshot", "take"): "take_screen_shot.md",
    ("countdown", "play"): "play.md", ("countdown", "reset"): "reset.md",
    ("countdown", "stop"): "stop.md",
    ("filter", "play"): "play.md", ("filter", "pause"): "pause.md",
    ("filter", "resume"): "resume.md", ("filter", "cancel"): "cancel.md",
    ("multiplier", "play"): "play.md", ("multiplier", "stop"): "stop.md",
    ("particles", "play"): "play.md", ("particles", "stop"): "stop.md",
    ("sprite", "play"): "play.md", ("sprite", "pause"): "pause.md",
    ("video", "play"): "play.md", ("video", "pause"): "pause.md",
    ("video", "rewind"): "rewind.md", ("video", "resume"): "resume.md",
    ("video", "muteUnmute"): "mute_unmute.md", ("video", "seek"): "seek.md",
    ("web", "goto"): "go_to_url.md",
    ("physics", "applyForce"): "apply_force.md", ("physics", "gravity"): "invert_gravity.md",
    ("physics", "setBodyType"): "body_type.md",
    ("layer", "frontBack"): "front_back.md", ("layer", "showHide"): "show_hide.md",
    ("image", "edit"): "edit_image.md", ("language", "set"): "set_language.md",
    ("page", "gotoPage"): "go_to_page.md", ("page", "reload"): "reload_page.md",
    ("page", "autoPlay"): "auto_play.md",
    ("page", "showHideNavigation"): "show_hide_navigation.md",
}


def catalogue():
    """[(category, menu row, class, [commands])] straight from model.lua."""
    out = subprocess.run(["lua", "-"], cwd=PLUGIN, input=LUA, capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit("lua failed: " + out.stderr.strip()[:400])
    rows = []
    for line in out.stdout.strip().splitlines():
        cat, row, cls, cmds = line.split("|")
        rows.append((cat, row, cls, cmds.split(",") if cmds else []))
    return rows


def page_for(cls, cmd):
    return PAGE.get((cls, cmd), re.sub(r"(?<!^)(?=[A-Z])", "_", cmd).lower() + ".md")


def coverage():
    present = right = 0
    for cat, _row, cls, cmds in catalogue():
        if not cls:
            continue
        book, page, folder = HOST.get(cls, (None, None, None))
        for cmd in cmds:
            present += 1
            target = DOCS / folder / page_for(cls, cmd) if folder else None
            ok = target is not None and target.is_file()
            right += 1 if ok else 0
            print(f"{'ok  ' if ok else 'MISS'} {cat}/{cls}/{cmd}"
                  f"  ->  {target.relative_to(DOCS) if ok else '(no page)'}")
    extra = [p for p in DOCS.rglob("*.md") if p.name != "_index.md"]
    print(f"\ncatalogue commands: {present}   pages in the right folder: {right}"
          f"   pages on disk: {len(extra)}")


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def wait_for_quit(timeout=25):
    """Block until no Simulator process is left.

    A plain `sleep 2` after the quit event is not enough: the next launch then attaches to a
    window that is still tearing down, and the app dies on its own a few seconds in — the
    symptom is one successful shot followed by `connection refused` on the next command.
    """
    deadline = time.time() + timeout
    while time.time() < deadline:
        out = run(["pgrep", "-f", "Corona Simulator.app/Contents/MacOS"]).stdout.strip()
        if not out:
            return True
        time.sleep(0.5)
    return False


def wait_for_server(timeout=40, url="http://127.0.0.1:9090/"):
    """Block until the editor's HTTP server answers, instead of a fixed 12s.

    A cold launch is 8-15s and a warm one is faster; a fixed sleep is either wrong or
    slow. The route answers 200 with a JSON body once Pegasus is listening.
    """
    deadline = time.time() + timeout
    while time.time() < deadline:
        code = run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-m", "2", url]).stdout.strip()
        if code not in ("", "000"):
            return True
        time.sleep(0.5)
    return False


def sim_windows():
    """[(id, x, y, w, h)] for every on-screen Simulator window, biggest first.

    A runtime error in the page under test opens a **sheet** — a second Simulator window of a
    few hundred pixels, attached over the editor. Taking the first window id then captures the
    sheet's parent by luck, but an alert left on screen is baked into the image
    (`Interactions/screenshot` did exactly that: `screenshotAction.lua:104` `media.save()` fails
    during the page's selfcheck, and the shot was the alert, not the panel).
    """
    swift = ('import CoreGraphics\n'
             'let l = CGWindowListCopyWindowInfo([.optionOnScreenOnly], kCGNullWindowID) as! [[String: Any]]\n'
             'for w in l where (w[kCGWindowOwnerName as String] as? String) == "Corona Simulator" {\n'
             '  let b = w[kCGWindowBounds as String] as! [String: Any]\n'
             '  print(w[kCGWindowNumber as String]!, b["X"]!, b["Y"]!, b["Width"]!, b["Height"]!)\n}\n')
    pathlib.Path("/tmp/winid.swift").write_text(swift)
    out = []
    for line in run(["swift", "/tmp/winid.swift"]).stdout.strip().splitlines():
        parts = line.split()
        if len(parts) == 5:
            wid, x, y, w, h = (int(float(v)) for v in parts)
            out.append((wid, x, y, w, h))
    return sorted(out, key=lambda r: r[3] * r[4], reverse=True)


def window_id():
    wins = sim_windows()
    return str(wins[0][0]) if wins else None


def dismiss_alerts():
    """Click the OK of a Simulator sheet, if one is up.

    The sheet is the only small window the app owns; its button sits centred near the bottom
    (`cliclick` is the only thing here that can click inside a modal — System Events cannot see
    the sheet's buttons, `-1728`). Returns the number of sheets dismissed.
    """
    clicked = 0
    for _wid, x, y, w, h in sim_windows():
        if w < 700 and h < 400:
            run(["cliclick", f"c:{x + w // 2},{y + int(h * 0.8)}"])
            time.sleep(1.0)
            clicked += 1
    return clicked


def capture(args):
    kwik = args.get("kwik", str(HOME / "GitHub/kwik5-CLI/kwik"))
    force = "--force" in sys.argv
    only = [a for a in sys.argv[2:] if not a.startswith("-") and a != "--kwik"]
    if "--kwik" in sys.argv:
        kwik = sys.argv[sys.argv.index("--kwik") + 1]
        only = [a for a in only if a != kwik]
    backup = pathlib.Path("/tmp/main-before-capture.lua")
    backup.write_bytes((SAMPLE / "Solar2D/main.lua").read_bytes())
    captured, misses = 0, []
    try:
        for _cat, _row, cls, cmds in catalogue():
            if only and cls not in only:
                continue
            if not cls:
                continue
            book, page, folder = HOST[cls]
            envf = SAMPLE / "Solar2D/main.lua"
            s = envf.read_text()
            s = re.sub(r"^env\.book\s*=.*$", f'env.book   = "{book}"', s, count=1, flags=re.M)
            s = re.sub(r"^env\.page\s*=.*$", f'env.page = "{page}"', s, count=1, flags=re.M)
            envf.write_text(s)
            run(["osascript", "-e", 'tell application "Corona Simulator" to quit'])
            wait_for_quit()
            if "simulator started" not in run([kwik, "run", ".", "--http-server",
                                               "--log-file", f"/tmp/cap-{cls}.log"], cwd=SAMPLE).stdout:
                misses.append((cls, "*", "launch failed"))
                continue
            if not wait_for_server():
                # the launcher window is what a dead launch leaves on screen, and it is what
                # 20 props captures in this tree actually contain — fail loudly instead
                misses.append((cls, "*", "the editor server never answered (launcher window?)"))
                run(["osascript", "-e", 'tell application "Corona Simulator" to quit'])
                continue
            time.sleep(1.0)
            dismiss_alerts()
            for cmd in cmds:
                img = DOCS / folder / "img" / (page_for(cls, cmd).replace(".md", "-props.png"))
                img.parent.mkdir(parents=True, exist_ok=True)
                if img.exists() and not force:
                    continue
                run([kwik, "editor", "select", "--action", cmd, "--edit"], cwd=SAMPLE)
                r = run([kwik, "editor", "select", "--action", cmd, "--index", "1"], cwd=SAMPLE)
                if "success: true" not in r.stdout:
                    diag = [x.strip() for x in r.stdout.splitlines() if "miss" in x]
                    misses.append((cls, cmd, diag[-1] if diag else "no diagnosis"))
                    continue
                time.sleep(1.2)
                dismiss_alerts()
                run(["osascript", "-e", 'tell application "Corona Simulator" to activate'])
                time.sleep(0.4)
                wid = window_id()
                if not wid:
                    misses.append((cls, cmd, "no window"))
                    continue
                run(["screencapture", "-x", "-o", "-l", wid, str(img)])
                print(f"{cls}.{cmd} idx=1 -> {img.relative_to(DOCS)}", flush=True)
                captured += 1
            run(["osascript", "-e", 'tell application "Corona Simulator" to quit'])
            wait_for_quit()
    finally:
        (SAMPLE / "Solar2D/main.lua").write_bytes(backup.read_bytes())
    print(f"\ncaptured {captured}")
    for m in misses:
        print("MISS", m)


def surface_slugs():
    """folder -> the slug used for that _index.md's two captures.

    The docs folder name is the page's own name, which is not always the menu row's
    (`Replacements/multipliers` documents the `Multiplier` row, `Controls/code` the
    `External Code` row), so the slug comes from the folder and never from the row.
    """
    out = {}
    for folder in (p.parent for p in DOCS.rglob("_index.md")):
        out[folder.relative_to(DOCS).as_posix()] = folder.name.lower().replace(" ", "_")
    return out


def surfaces(args):
    """One editor window per _index.md: `commandView`, then `commandbox`.

    Both surfaces are on screen in the action panel (`kwik/editor/action/commandView.lua`,
    `commandbox.lua`), so the two images differ by which one the shot is *about*:

      <slug>-commandview.png          the palette, as the panel opens
      <slug>-commandbox.png           the palette + the class's entry box, which is what
                                      clicking the class's palette row puts on screen

The click is `select --table commandView --class <visible row name>` — the **menu row**
("External Code"), not the commandClass ("externalcode"). For a leaf row it dispatches the
create flow (`controller/index.lua:48-60` hardcodes `isNew = true`) and the commandbox
appears filled with that class's entries. For a **category** row (Controls, Interactions,
Replacements) there is no commandClass and therefore no box: the same click expands the
children in place, so the second image is `<slug>-commandview-expanded.png` instead.

Nothing here persists: a select prepares editor state, Save writes (`D3`).
"""
    kwik = args.get("kwik", str(HOME / "GitHub/kwik5-CLI/kwik"))
    force = "--force" in sys.argv
    only = [a for a in sys.argv[2:] if not a.startswith("-") and a != "--kwik"]
    if "--kwik" in sys.argv:
        kwik = sys.argv[sys.argv.index("--kwik") + 1]
        only = [a for a in only if a != kwik]

    slugs = surface_slugs()
    backup = pathlib.Path("/tmp/main-before-surfaces.lua")
    backup.write_bytes((SAMPLE / "Solar2D/main.lua").read_bytes())
    captured, misses = 0, []
    try:
        for cat, row, cls, cmds in catalogue():
            key = cls or cat
            host = HOST.get(cls) if cls else HOST[first_leaf_class(cat)]
            if host is None:
                # a menu row the docs have no folder for (`Replacements/ReadMe` declares
                # no commands and documents nothing here)
                misses.append((key, "*", "no docs folder for this class"))
                continue
            folder = host[2] if cls else cat
            if only and key not in only and folder not in only:
                continue
            slug = slugs.get(folder)
            if slug is None:
                misses.append((key, "*", f"no _index.md in {folder}"))
                continue
            leaf = bool(cls)
            expand = cat if (leaf and row != cat) else None
            book, page, _f = host
            shots = [("commandview", None)]
            shots.append(("commandbox", row) if leaf else ("commandview-expanded", row))
            paths = [(name, DOCS / folder / "img" / f"{slug}-{name}.png") for name, _ in shots]
            if not force and all(p.exists() for _n, p in paths):
                print(f"skip {slug} (both images exist; --force to retake)", flush=True)
                continue

            envf = SAMPLE / "Solar2D/main.lua"
            s = envf.read_text()
            s = re.sub(r"^env\.book\s*=.*$", f'env.book   = "{book}"', s, count=1, flags=re.M)
            s = re.sub(r"^env\.page\s*=.*$", f'env.page = "{page}"', s, count=1, flags=re.M)
            envf.write_text(s)
            run(["osascript", "-e", 'tell application "Corona Simulator" to quit'])
            wait_for_quit()
            if "simulator started" not in run([kwik, "run", ".", "--http-server",
                                               "--log-file", f"/tmp/surf-{slug}.log"],
                                              cwd=SAMPLE).stdout:
                misses.append((key, "*", "launch failed"))
                continue
            if not wait_for_server():
                misses.append((key, "*", "the editor server never answered"))
                run(["osascript", "-e", 'tell application "Corona Simulator" to quit'])
                continue
            # a page whose selfcheck raises opens a runtime-error sheet over the editor
            time.sleep(1.0)
            dismiss_alerts()

            # the palette has rows only once the action editor is open, so open it on the
            # class's first command (the row is not changed, only revealed)
            opener = cmds[0] if cmds else first_command(first_leaf_class(cat))
            r = run([kwik, "editor", "select", "--action", opener, "--edit"], cwd=SAMPLE)
            if "success: true" not in r.stdout:
                misses.append((key, "*", "could not open the action editor: " + opener + " :: " +
                               first_diag(r.stdout + r.stderr)))
                run(["osascript", "-e", 'tell application "Corona Simulator" to quit'])
                continue

            for name, class_arg in shots:
                if name == "commandview" and expand:
                    # a child row (`Action`, `Timer`, …) is not in the palette until its
                    # category is the active entry: commandView builds children only
                    # `if self.activeEntry == <category row>` (commandView.lua:88).
                    r = run([kwik, "editor", "select", "--table", "commandView", "--class", expand], cwd=SAMPLE)
                    if "success: true" not in r.stdout:
                        misses.append((key, "expand " + expand, first_diag(r.stdout)))
                        break
                    time.sleep(1.2)
                if class_arg is not None:
                    r = run([kwik, "editor", "select", "--table", "commandView", "--class", class_arg],
                            cwd=SAMPLE)
                    if "success: true" not in r.stdout:
                        misses.append((key, name, first_diag(r.stdout)))
                        break
                    time.sleep(1.2)
                dismiss_alerts()
                run(["osascript", "-e", 'tell application "Corona Simulator" to activate'])
                time.sleep(0.5)
                wid = window_id()
                if not wid:
                    misses.append((key, name, "no window"))
                    break
                img = DOCS / folder / "img" / f"{slug}-{name}.png"
                img.parent.mkdir(parents=True, exist_ok=True)
                run(["screencapture", "-x", "-o", "-l", wid, str(img)])
                print(f"{key}: {img.relative_to(DOCS)}", flush=True)
                captured += 1
            run(["osascript", "-e", 'tell application "Corona Simulator" to quit'])
            time.sleep(2)
    finally:
        (SAMPLE / "Solar2D/main.lua").write_bytes(backup.read_bytes())
    print(f"\nwrote {captured} image(s)")
    for m in misses:
        print("MISS", m)


def wire_surfaces():
    """Put the two captures on the class page they belong to.

    A class page is a **section** (`…/actions/animation/`), one segment above its command
    pages, so its images cannot use the `../img/` the command pages use — it passes
    `prefix="."` and points at its own `img/` directory. Idempotent: a page that already
    names its images is left alone, and a class with no captures yet is reported rather
    than half-written.
    """
    slugs = surface_slugs()
    wired, pending = 0, []
    for cat, row, cls, cmds in catalogue():
        host = HOST.get(cls) if cls else HOST[first_leaf_class(cat)]
        if host is None:
            continue
        folder = host[2] if cls else cat
        slug = slugs.get(folder)
        page = DOCS / folder / "_index.md"
        if slug is None or not page.is_file():
            continue
        cv = DOCS / folder / "img" / f"{slug}-commandview.png"
        cb = DOCS / folder / "img" / f"{slug}-commandbox.png"
        exp = DOCS / folder / "img" / f"{slug}-commandview-expanded.png"
        if not cv.exists():
            pending.append(f"{folder} (no captures yet)")
            continue
        text = page.read_text()
        if f"{slug}-commandview.png" in text:
            continue
        if row != cat:
            where = f"**{row}** is the row under **{cat}**"
        else:
            where = f"**{row}** is the row"
        images = [(f"{slug}-commandview.png", "")]
        if not cls and exp.exists():
            # A category row declares no commandClass, so its click expands its children
            # instead of filling the entry box (`controller/index.lua:36-38` branches on it).
            lead = (f"Where this class sits in the panel: `commandView` is the command list on the "
                    f"left, and {where} — a category, so choosing it expands its classes in place.")
            images.append((f"{slug}-commandview-expanded.png", ""))
        elif cb.exists():
            lead = (f"Where this class sits in the panel: `commandView` is the command list on the "
                    f"left, and {where}; choosing it fills `commandbox` with its "
                    f"{len(cmds)} commands.")
            images.append((f"{slug}-commandbox.png", ""))
        else:
            lead = f"Where this class sits in the panel: {where} in `commandView`."
        block = ["", lead, ""]
        for name, _alt in images:
            block += [f'{{{{<img src="img/{name}" width="600" prefix=".">}}}}', ""]
        page.write_text(text.rstrip("\n") + "\n" + "\n".join(block).rstrip("\n") + "\n")
        print(f"wired {page.relative_to(DOCS)}" + f" ({len(images)} image(s))")
        wired += 1
    print(f"\nwired {wired} page(s)")
    for p in pending:
        print("PENDING", p)


def first_diag(stdout):
    lines = [x.strip() for x in stdout.splitlines()
             if "not found" in x or "miss" in x or "cannot" in x or "error:" in x]
    return lines[-1] if lines else "select failed"


def first_leaf_class(cat):
    """A category row has no page of its own; the panel is the same on any of its
    children's pages, so the first child supplies book/page."""
    for c, _row, cls, _cmds in catalogue():
        if c == cat and cls:
            return cls
    raise SystemExit(f"no command class under {cat}")


def first_command(cls):
    """The action to open the editor on, for a class.

    A **category** row has no commands of its own, so `--action` has to name one of its
    children's — otherwise the palette never opens (`commandView has no rows and cannot be
    opened: no action to open`) and its own row is unreachable.
    """
    for _c, _row, name, cmds in catalogue():
        if name == cls and cmds:
            return cmds[0]
    return ""


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "coverage"
    if cmd == "coverage":
        coverage()
    elif cmd == "capture":
        capture({})
    elif cmd == "capture-surfaces":
        surfaces({})
    elif cmd == "wire-surfaces":
        wire_surfaces()
    else:
        sys.exit(__doc__)

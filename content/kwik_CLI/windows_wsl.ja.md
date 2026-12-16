---
title: "Windows (WSL)"
chapter: true
weight: 2
translation: pending
translation_note: English body; Japanese pending
---

On Windows, Kwik runs in **WSL**. PowerShell and `cmd.exe` are not supported
terminals for the CLI, and the Simulator to launch is the **Windows** Solar2D /
Corona Simulator — never a Linux build of it, even though one may be installed
beside you inside WSL.

This page is the whole environment spec: which terminal, which binary, which
Simulator, where the project lives.

## The rules

| | Use this | Do not use this |
|---|---|---|
| terminal | any WSL2 shell — bash, zsh | PowerShell, `cmd.exe`, a Windows Terminal profile that opens one of them |
| CLI | the **Linux** build, installed inside WSL | a Windows `.exe` build of `kwik` |
| Simulator | the **Windows** Solar2D / Corona Simulator (`Corona Simulator.exe`), launched from WSL | any **Linux** Solar2D — the snap `solar2d`, `/opt/Corona/Corona Simulator` |
| project | on the Windows filesystem, `/mnt/c/…` | inside the WSL filesystem (`/home/$USER/…`, `\\wsl$\…`) |

The pairing looks odd and is deliberate: a Linux CLI in WSL drives a *Windows*
Simulator. The Simulator is a Windows program because that is where Photoshop,
the PSDs and the exported texture pages are; a Linux Simulator inside WSL renders
through a different image path, has no Photoshop next to it, and is not the
runtime the PSD → book pipeline is tested against.

## Install the CLI inside WSL

```bash
curl -fsSL https://raw.githubusercontent.com/Kwik-Dev/kwik5-CLI/main/install.sh | sh
kwik version
kwik doctor
```

`install.sh` decides by `uname -s`, so inside WSL it installs
`kwik_<version>_linux_<arch>.tar.gz`. Nothing has to be installed on the Windows
side for the CLI itself. See [Installing kwik]({{% relref "/kwik_CLI/install" %}})
for pinning a version or a directory.

## Point it at the Windows Simulator

Discovery is the problem the other way round: the CLI is a Linux build, so its
default search list is the *Linux* one —

```text
/snap/bin/solar2d
/var/lib/snapd/snap/bin/solar2d
~/.local/bin/solar2d
/opt/Corona/Corona Simulator
```

— i.e. exactly the binary this page tells you not to use. Under WSL the Simulator
path has to be given, and the sources are tried in this order:

1. `--solar2d <path>`
2. `KWIK_SOLAR2D_PATH`
3. the path remembered in `.kwik/project.json` (`solar2d.path`)
4. the platform default (the Linux list above)

The Windows installer is 32-bit, so on a 64-bit machine it lands in
`Program Files (x86)`. Put this in `~/.bashrc`:

```bash
export KWIK_SOLAR2D_PATH="/mnt/c/Program Files (x86)/Corona Labs/Corona/Corona Simulator.exe"
```

or per run, or per project:

```bash
kwik run MyBook --solar2d "/mnt/c/Program Files (x86)/Corona Labs/Corona/Corona Simulator.exe"
kwik run MyBook && kwik doctor MyBook     # shows which candidate won
```

Only a path found by **default discovery** is written into the manifest;
`--solar2d` and `KWIK_SOLAR2D_PATH` stay per-invocation choices and never become
the project's default. `kwik doctor` prints every candidate it tried when it finds
nothing, which is the fastest way to see you are pointing at a snap install.

## The exporter panel

The same split applies to `kwik exporter`: Photoshop is a Windows program, so the
CLI resolves its three prerequisites across the boundary rather than inside the
distro.

| | How it is answered from WSL |
|---|---|
| which Photoshop | the Windows installs under `/mnt/c/Program Files/Adobe/Adobe Photoshop */Photoshop.exe`, newest first (`--path` and `KWIK_PHOTOSHOP_PATH` still win) |
| is it running | Windows' `tasklist`, not `pgrep` — `pgrep` cannot see a Windows process, and it *does* match a WSL command line that merely mentions the string, which reported Photoshop as running when it was not |
| where the panel data is | `%APPDATA%` asked from `cmd.exe`, then converted with `wslpath -u`. Neither the variable nor the Windows profile name exists inside the distro |
| starting it | `kwik exporter launch` runs the `.exe` through interop, from the drive root so it does not inherit a UNC working directory |

```text
$ kwik exporter status
==> project .
warn Photoshop is not running — /mnt/c/Program Files/Adobe/Adobe Photoshop 2027/Photoshop.exe
warn exporter panel is not connected (no plugin heartbeat in .kwik/exporter)
    open Photoshop and the Kwik Exporter panel (Window ▸ Extensions ▸ Kwik Exporter)
```

The mailbox itself never crosses the boundary: it is a directory inside the
project (`<project>/.kwik/exporter/outbox|inbox`), which both sides read through
the same `/mnt/c` path. See [Photoshop exporter]({{% relref "/kwik_CLI/exporter" %}}).

## Where the project goes

Keep projects under `/mnt/c/…`. The Simulator is a Windows process: it reads
`Solar2D/main.lua`, the images and the exported PSD pages through Windows
paths, and the exporter writes its output next to the PSD. A project inside the
WSL filesystem is only reachable through the `\\wsl$\` share — a network-style
hop for every texture — and any Windows-side tool (Photoshop, the exporter, VS
Code opened from the Windows start menu) then edits a different tree than the one
`git` sees in WSL.

Under `/mnt/c` the only remaining mismatch is the *form* of the path; see the
first gap below.

### A concrete location

Pick one home for books on the Windows side and stay in it. Two that work:

| Windows | WSL (what you type) | good for |
|---|---|---|
| `C:\Users\<username>\Documents\Kwik` | `/mnt/c/Users/$USER/Documents/Kwik` | one folder of books, nothing else in it |
| `C:\Users\<username>\GitHub` | `/mnt/c/Users/$USER/GitHub` | books versioned beside your other repositories |

`<username>` is your Windows profile name; in the WSL column it is `$USER`, which
the shell expands — so those paths are literal, nothing to substitute by hand.

Both are ordinary Windows directories under your profile, which is the point:
Photoshop, the exporter and the Simulator open them by double-click, and WSL
sees the same bytes. The whole setup then reads:

```bash
# in WSL
mkdir -p "/mnt/c/Users/$USER/Documents/Kwik"
cd "/mnt/c/Users/$USER/Documents/Kwik"
kwik new MyBook                     # creates ./MyBook here
kwik run MyBook                     # → C:\Users\<username>\Documents\Kwik\MyBook
```

`kwik new MyBook` creates `./MyBook` relative to the current directory (or pass
`--dir <path>`), so the directory you `cd` into is the decision. One book per
subdirectory, and the tree is just a git repository — nothing outside it is
written except `~/.kwik/…` inside WSL.

Three things to avoid in the path:

- **A `Documents` folder that is redirected to OneDrive.** On most Windows 11
  installs `C:\Users\<username>\Documents` is really
  `C:\Users\<username>\OneDrive\Documents`. It exists, it looks right, and the sync
  client then fights the Simulator over PSDs and the exporter's output. Check it
  in WSL — a redirected folder shows up as a link — and if it is redirected use a
  plain folder such as `C:\Users\<username>\Kwik` or
  `C:\Users\<username>\GitHub` instead:

  ```bash
  ls -l /mnt/c/Users/$USER | grep Documents
  # drwxrwxrwx ... Documents -> OneDrive/Documents      ← redirected, avoid it
  ```
- **The WSL filesystem** (`/home/$USER/…`, or `\\wsl$\…` from Explorer) — see above.
- **A path on a network share or under `C:\Program Files`** — the Simulator and
  the exporter write next to the PSD, and neither is allowed to there.

Spaces are fine — the CLI quotes every path it passes — so
`C:\Users\John Smith\Documents\Kwik Books` works; the table above just keeps it
boring.

## What the CLI does differently here

`kwik.platform().wsl` is the switch — it reads `WSL_DISTRO_NAME` / `WSL_INTEROP` and
the kernel release string, so a container of the same distro still counts as plain
Linux. Four things change, all of them because the Simulator is a Windows program:

| What | Why it has to |
|---|---|
| discovery looks **only** for the Windows Simulator | a snap or `/opt` Solar2D is a different runtime, so it is not offered as a fallback. `Program Files (x86)` is checked first: the installer is 32-bit, so a 64-bit machine has no `Program Files` copy |
| `-no-console` goes **without a value** | the Windows Simulator reads a value there as a project path (`Simulator.cpp:260`), so `-no-console YES` — the macOS spelling — becomes "open the project `YES`" |
| the project path is **translated and absolute** (`wslpath -w`) | a Windows process cannot open `/mnt/c/…`, and its working directory is not yours |
| `--singleton` uses **`tasklist`/`taskkill` by image name** | `pgrep` and `kill` cannot see or signal a Windows process. The tools are located through `wslpath -u C:\Windows\System32`, not `$PATH`: `appendWindowsPath` is configurable and often absent |

`kwik doctor` reports what it found, and `kwik version` says so on its host line:

```text
$ kwik doctor
 ok Solar2D Simulator: /mnt/c/Program Files (x86)/Corona Labs/Corona/Corona Simulator.exe (default)

$ kwik version
kwik 0.1.0
    lua: Lua 5.1
    host: linux/amd64 (WSL — the Simulator is the Windows one)
```

A run then hands the Simulator exactly what Windows expects:

```text
$ kwik run MyBook
    path handed to the Simulator: C:\Users\<username>\Documents\Kwik\MyBook\Solar2D\main.lua
==> launching /mnt/c/Program Files (x86)/Corona Labs/Corona/Corona Simulator.exe
    simulator from: default
 ok simulator started (pid 4242)
```

and the Simulator's own log confirms it from the other side —
`Loading project from: C:\Users\<username>\Documents\Kwik\MyBook\Solar2D`.

A project on the distro's filesystem works too (the path arrives as
`\\wsl.localhost\…`), which is what makes a first trial painless; it stays second
best for the reason above.

Two flags still describe macOS only, and say so rather than failing silently:
`--refresh` (relaunch on resource change is a macOS user default) and the
Simulator **window activation** in `--editor` (best-effort through `powershell.exe`;
`--no-activate` skips it).

## Related

- [Running a project]({{% relref "/kwik_CLI/run" %}}) — the launch line, log modes, `--editor`
- [Troubleshooting]({{% relref "/kwik_CLI/troubleshooting" %}}) — exit codes and the platform matrix
- [System requirements]({{% relref "/introduction/system_requirements" %}}) — Photoshop, Solar2D, VS Code

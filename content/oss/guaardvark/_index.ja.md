---
title: Guaardvark
weight: 35
translation: pending
translation_note: English body; Japanese pending
---

![Guaardvark](img/guaardvark-banner-light.png)

> **Why this page is in the OSS chapter, not in Reference.** Guaardvark is not a Kwik component. It is
a fork of [guaardvark/guaardvark](https://github.com/guaardvark/guaardvark), Albenze, Inc.'s MIT
project, and it is listed beside the repositories this project does own because it is part of what a
customer runs: the local generation backend behind `kwik script run render_*`, `kwik setup` and
`biscuit-comes-home`. Upstream owns the substance and the documentation for it — nothing of theirs is
copied here — so what follows is a pointer plus the fork's own delta.

**The self-hosted AI studio.** Guaardvark runs entirely on your own machine — no
cloud APIs required by default — and combines a coding agent and 20-agent
swarms, screen agents with their own real desktop, self-tuning RAG, continuous
voice chat, and a full media pipeline: video, image, full-song music, neural
voice. One install, one GPU, everything on your machine. Your machine. Your
data. Your rules.

> **Original upstream project:** [guaardvark.com](https://guaardvark.com/) ·
> [github.com/guaardvark/guaardvark](https://github.com/guaardvark/guaardvark) —
> the project home, feature tour, and video series.
>
> **This fork:** [github.com/Kwik-Dev/guaardvark](https://github.com/Kwik-Dev/guaardvark)
> (branch `cloud-plus`) — keeps the cloud chat providers that upstream removed,
> adds the features described in [Fork Features](cloud-plus/), and carries its
> own CLI command surface. It tracks upstream release by release: the fork's
> `cloud-plus` is **upstream 3.9.0 (2026-12-06) plus that delta**, and `main` is a
> bare mirror of `upstream/main` so the two can be diffed.
>
> The upstream documentation is **not copied here** — it lives in the original
> repository and is always current there. The links below point at it directly.

## What it is

Guaardvark is a **self-hosted, offline-first AI workstation**. It runs entirely
on your hardware and brings together:

- **Chat & agents** — an AI assistant with a three-tier brain, plus autonomous
  screen agents that see and control a real Ubuntu desktop
- **Coding swarms** — up to 20 parallel coding agents in isolated git worktrees
- **Media generation** — text/image-to-video, image gen, music, neural voice,
  and 4K/8K upscaling, all local
- **Knowledge** — hybrid RAG over your own documents and code
- **Media production** — a 5-role Film Crew, a beat-synced music-video director,
  and a built-in video editor

It is a **modular monolith with GPU-plugin sidecars**: a Flask backend, a
React/Vite frontend, a Python CLI, and per-feature plugins (ComfyUI, Swarm,
Discord, Audio Foundry, and more).

> **Key principle:** local-first and offline by default. No telemetry or cloud
> unless you explicitly opt in. Media generation and embeddings stay local; only
> chat can optionally route to a cloud provider.

## Works with your coding agent

Claude Code, Cursor, Codex, OpenClaw, and Gemini CLI drive every flow above
through the built-in MCP server and fifteen agent skills — "make a music video
from this song", "film this script", "train a LoRA of this character", "swarm
this refactor". The agent queues the job on your GPU and polls it to the
finished file.

## Install

```bash
GUAARDVARK_REPO_URL=https://github.com/Kwik-Dev/guaardvark.git \
GUAARDVARK_BRANCH=cloud-plus \
curl -fsSL https://raw.githubusercontent.com/Kwik-Dev/guaardvark/cloud-plus/install.sh | bash
```

> Those two variables are not optional on this fork. `install.sh` defaults to
> `guaardvark/guaardvark` on `main` — upstream, not this branch.

Runs on Linux with one NVIDIA card — 16 GB for the full video stack, from 6 GB
for a Wan 2.2 5B clip. Apple Silicon runs image generation and LoRA training on
Metal (MPS); Windows through WSL2 is supported, with Docker Desktop as the
containerised alternative. See upstream's
[docs/HARDWARE.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/HARDWARE.md)
for the tier-by-tier picture, and the fork's
[docs/MACOS.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/MACOS.md)
for what the fork changed about macOS (Metal, the shared ComfyUI model home, the
Discord voice path).

## What `kwik setup` does about it — nothing, yet

**Neither `kwik setup` nor `kwik doctor` installs, upgrades or even looks for
Guaardvark.** Whether you already have it or have never installed it makes no
difference to either command, and the order of the two installs does not matter:
the installer above is the only thing that installs the backend, and `kwik`
reaches it over HTTP at run time, never by assuming a path.

- `kwik setup` asks about the four **toolchain** tools it shells out to:
  `ffmpeg`, `ffprobe`, `python3` (with `psd-tools`, `pillow`, `pyyaml`, `numpy`),
  and `iconutil` on macOS. That is the whole of it today —
  [The toolchain `kwik setup` asks about]({{% relref "/oss/toolchain" %}}) is the long form.
- `kwik doctor` reports those same four, read-only. Nothing in it looks for a
  Guaardvark checkout, a running server, or a ComfyUI install.
- The backend half — `--native`/`--docker`, the model-weight menu,
  `--cloud-only`, `--remove` — is **specified and not built** (`SPEC.md` §30.4,
  `media-requirements.md` REX.3–REX.6). `kwik setup --native` today is `kwik
  setup`: the flag is ignored, not rejected, so it silently does the toolchain
  half and none of the backend.

**Already installed?** Keep it. Point the scripts at it — the four variables in
[Running it all locally]({{% relref "/oss/local" %}}) are the whole coupling —
and do not re-run the installer over a working tree to "register" it with `kwik`;
there is nothing to register.

**Not installed, and not planning to?** A book drawn in Photoshop needs no
backend at all. The only things missing are the scripts that call out to
Guaardvark (`render_pages`, `render_local`, `upscale_plates`); the rest of the
pipeline — the PSD, the page tree, the Lua, the Simulator — never consults it.

## Documentation

The originals live in the Guaardvark repositories, so they are never stale here:

| Document | Where it lives |
|---|---|
| **README** — marquee overview, comparison tables, quick start | [Kwik-Dev/guaardvark → README.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/README.md) |
| **A Practical Guide** — every subsystem and feature area in depth | [Kwik-Dev/guaardvark → docs/GUAARDVARK_GUIDE.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/GUAARDVARK_GUIDE.md) |
| **Feature Guide with Screenshots** — one screen per feature (31 captures) | [Kwik-Dev/guaardvark → docs/GUAARDVARK_GUIDE_SCREENSHOTS.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/GUAARDVARK_GUIDE_SCREENSHOTS.md) · [browse the screenshots here](screenshots/) |
| **Practical Guide (日本語)** | [docs/guaarvark_guide_jp.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/guaarvark_guide_jp.md) |
| **Architecture** | [docs/ARCHITECTURE.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/ARCHITECTURE.md) |
| **Generation stack diagram** — ComfyUI, Audio Foundry, Ollama, whisper/Piper and how `start.sh` boots them | [docs/GENERATION_DIAGRAM.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/GENERATION_DIAGRAM.md) |
| **macOS notes** — Metal, shared ComfyUI models, Discord voice | [docs/MACOS.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/MACOS.md) |
| **Capabilities** — the exhaustive enumerated feature list | [CAPABILITIES.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/CAPABILITIES.md) |
| **Install guide** | [INSTALL.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/INSTALL.md) |
| **Features / Known bugs** | [FEATURES.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/FEATURES.md) · [KNOWN_BUGS.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/KNOWN_BUGS.md) |
| **Upstream (local-only) README** | [guaardvark/guaardvark → README.md](https://github.com/guaardvark/guaardvark/blob/main/README.md) |

## In this section

| Page | What it covers |
|---|---|
| [Fork Features](cloud-plus/) | What the `cloud-plus` fork adds over upstream: cloud providers, the fork's CLI command groups, MPS/ComfyUI work (now upstream), Film Crew upgrades, FFmpeg, RunPod LoRA training, ComfyUI idle unload |
| [Feature Guide with Screenshots](screenshots/) | A local copy of the 31 screen captures from the feature guide — most of the app, not all of it |
| [RAG with kwik CLI]({{% relref "/oss/guaardvark/rag-with-kwik-cli" %}}) | How the local retrieval index is built — embedding model, pgvector, reindexing — and how `kwik rag search`, `ask` and `status` read it |

## Credits

Guaardvark is created and maintained by the Guaardvark project
([guaardvark.com](https://guaardvark.com/) ·
[github.com/guaardvark/guaardvark](https://github.com/guaardvark/guaardvark)).
The fork referenced here is published at
[github.com/Kwik-Dev/guaardvark](https://github.com/Kwik-Dev/guaardvark). The
aardvark itself is a burrowing, nocturnal mammal native to Africa — the only
living member of the order *Tubulidentata*.

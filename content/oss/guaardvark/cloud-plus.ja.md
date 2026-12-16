---
title: Fork Features
weight: 36
translation: pending
translation_note: English body; Japanese pending
---

What `cloud-plus` adds over upstream

Guaardvark upstream went **local-only**: commit `001d960c` (*"remove(chat): cloud
chat providers and the master cloud switch"*, merged as `4fe7406a`) deleted the
Mistral provider, the provider-selection API, the `cloud_models_enabled` switch,
and the OpenAI-compatible route, on the position that *"Uncle Claude and the MCP
server are the supported ways to bring a hosted model in."*

The `Kwik-Dev` fork **does not take that position.** Its mainline is `cloud-plus`:
upstream plus the fork's own work. Local Ollama stays the default; the cloud
layer is opt-in and doubly gated.

| Ref | Role |
|---|---|
| `main` | Pure mirror of `upstream/main`, fast-forward only. Never receives fork work. |
| `cloud-plus` | The fork's mainline — upstream plus the fork's work. CI runs here. |
| `keep-cloud-providers` | The single commit that reverts upstream's removal — the canonical divergence record. |

> Full delta at any time:
> `git log --no-merges --oneline upstream/main..cloud-plus` and
> `git diff --stat upstream/main cloud-plus`.
>
> **Source:** [CLOUD_PLUS_FEATURES.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/CLOUD_PLUS_FEATURES.md) ·
> [docs/CLOUD_PLUS.md](https://github.com/Kwik-Dev/guaardvark/blob/cloud-plus/docs/CLOUD_PLUS.md)

## 1. Cloud LLM providers, re-introduced

The fork brings the deleted cloud-chat stack back and adds an OpenAI-compatible
layer with multi-provider escalation.

- **OpenAI-compatible chat provider** alongside the restored Mistral provider.
- **Smart multi-provider escalation** — an OpenAI-compatible endpoint as the
  primary chat brain, with a fallback/escalation path across providers. The
  OpenAI-compatible LLM guard and the Character Generator / consensus routing are
  gated on the master cloud switch.
- **The master cloud switch gates `get_default_llm` too** — when off, no local
  Ollama model is loaded while an OpenAI-compatible endpoint is active.
- **UTF-8 forced in cloud LLM streaming** — fixes mojibake on streamed replies.
- **`.env` opt-in variables documented** — the OpenAI base URL is required (no
  implicit `api.openai.com` default); vision uses `OLLAMA_BASE_URL` only.
- **Music-prompt rewriter respects cloud consent**, with a local fallback.

### Turning the cloud layer on

Three things must all be true before a single token leaves the machine:

1. **A provider is configured** in `.env` (the key/endpoint exists).
2. **The master switch is ON** — `cloud_models_enabled` (default **off**).
3. **That provider is selected** as the active chat provider.

A configured endpoint alone is never consent. Turn the switch off and chat
reverts to local Ollama immediately, whatever is selected.

```ini
# Mistral
MISTRAL_API_KEY=...
GUAARDVARK_MISTRAL_MODEL=mistral-large-latest   # optional

# Any OpenAI-compatible endpoint: OpenAI, OpenRouter, Groq, Together, vLLM, ...
GUAARDVARK_OPENAI_BASE_URL=https://openrouter.ai/api/v1   # required — no implicit default
GUAARDVARK_OPENAI_API_KEY=...                             # optional for local endpoints
GUAARDVARK_OPENAI_MODEL=gpt-4o-mini                       # optional
```

A bare `OPENAI_API_KEY` exported globally for other tools is **never** read — the
`GUAARDVARK_` prefix is what makes it opt-in. Restart the backend after editing
`.env`.

From the API:

```bash
B=${GUAARDVARK_URL:-http://localhost:5055}
curl -s $B/api/llm/provider                    # switch, provider, cloud_active, keys
curl -s -X POST $B/api/llm/cloud-enabled -H 'Content-Type: application/json' -d '{"enabled":true}'
curl -s -X POST $B/api/llm/provider      -H 'Content-Type: application/json' -d '{"provider":"openai"}'
curl -s -X POST $B/api/llm/provider/test       # live round-trip
```

`POST /api/llm/provider` **refuses** a cloud provider while the master switch is
off (`400`), and `get_active_provider()` silently degrades to Ollama if a
selected provider's key disappears — a missing key or a flipped-off switch can
never wedge chat into a dead provider.

In the UI: **Settings → Model Management**. The *Enable Cloud Models* toggle is
the master switch; a persistent banner reads *"⚠ Cloud model active — chat is
sent to …"* whenever a cloud provider is serving chat.

**What does not go to the cloud:** embeddings and RAG always stay on local
Ollama, whatever the chat provider is.

## 2. ComfyUI and the GPU (macOS / MPS) — contributed upstream

This was the largest block of net-new capability when the fork started: ComfyUI
image/video generation on Apple Silicon, with a live-serve probe instead of a
bundled-directory check. **Most of it is no longer fork-only.** PRs #182, #183
and #197 were merged into `upstream/main`, which now carries MPS, the Z-Image
ComfyUI route, the shared model home, the `/object_info` probe and the per-model
VRAM reserve — upstream's own `docs/HARDWARE.md` credits #182/#183 for them.
Read the list below as "what the fork contributed", not "what only the fork has":

- **MPS GPU support, auto-start, and status check for ComfyUI.** *Upstream.*
- **Engine detection from live `/object_info`** instead of the bundled dir — the
  health probe now proves the process on `:8188` is ours; a stranger's ComfyUI on
  the port no longer reads as "running". *Upstream.*
- **Z-Image generation on Apple Silicon via ComfyUI**, with LoRA applied
  model-only in the Z-Image graph and trained LoRAs auto-linked into ComfyUI.
  *Upstream.*
- **`/imagemodel comfyui` chat image backend**, accepted regardless of download
  status. *Upstream.*
- **VRAM reserve declared per model** in the registry (MiniMax H3 5.0 GB,
  Wan 2.2 14B 1.0 GB); a busy ComfyUI no longer orphans renders. *Upstream.*
- **Shared ComfyUI model home** via `GUAARDVARK_COMFYUI_DIR` (`~/ComfyUI-Shared`)
  plus an `extra_model_paths` bridge, so Guaardvark and Comfy Desktop share the
  same weights. *Upstream.*
- **ComfyUI idle model unload** — the one item here that is still fork-only.
  Nothing returns the weights a render just held on unified memory, so an idle
  ComfyUI keeps a 24 GB Z-Image resident and the next job is refused over
  memory the last one left behind. The fork unloads on **idle** (not per
  render, which would thrash a batch) once ComfyUI's own queue is empty:
  `GUAARDVARK_COMFYUI_MODEL_FREE_DELAY_S` (default `120`, `0` disables), via
  `POST /free`. It works for a Comfy Desktop on the same port too, since it
  asks ComfyUI rather than the plugin it launched.

## 3. Film Crew production

Live-UI and workflow upgrades on top of the Film Crew pipeline.

- **Live RenderProgress during the rendering stage.**
- **Resumable rendering + per-shot clip persistence** — pause/resume a render;
  each finished shot is saved immediately and skipped on retry.
- **Storyboard generation progress indicator**; subject LoRAs refreshed and
  missing ones dropped during storyboard generation.
- **Script templates loaded from `docs/film-crew-scripts`**, with a
  Fountain-to-Film-Crew conversion skill and sample.
- **Film Crew agents routed through the OpenAI-compatible provider**, gated on
  cloud consent.
- **Configurable I2V speed/quality env vars** and an **I2V model dropdown in the
  music-video approval panel**.
- **Collapsible alerts** in `ProductionDetail` and `CreateProductionDialog`.
- Final `final.mp4` plays in the browser and surfaces on the Production page.

## 4. Video editor and FFmpeg

- **FFmpeg still-to-video** generation with camera-only motion.
- **Configurable focus point** for FFmpeg Ken Burns zoom/pan, with pan directions
  including random.
- **Framing modes** — letterbox / zoom-to-fill / match-image.
- **Caption export/import** plus a code-editor editing surface for captions.
- **Drag-to-reorder in the video editor Bin panel**, with up/down arrow reorder
  buttons.
- FFmpeg batches made visible in the video library with correct counts.

## 5. Audio Foundry, voice, and music

- **MPS support plus a remote-capable Audio Foundry.**
- **STT routed through an external whisper.cpp server.**
- **Cloud music-prompt rewriter** with music generation progress.
- Audio guide (setup, models, MPS/CUDA, remote, whisper) added to docs.

## 6. Cast / LoRA

- **Per-run shot count (16/32) for character generation**, with angle
  distribution documented per shot count.
- Cast LoRA resolved from the user message in `generate_image`; cast generation
  on its own Celery queue.
- **Identity sync routed through qwen3.8 vision plus a cloud consensus model**,
  with a local fallback.
- **RunPod remote LoRA trainer** as an alternative plugin — SDK deps, pod runner,
  S3/R2 input staging and output bucket+prefix, in-service smoke mode
  (`plugins/runpod_lora_trainer/`).

## 7. UI / model management

- **Model-management UI plus a cloud model shown in the status bar.**
- **Collapsible alerts** — a shared click-to-fold alert component used in the
  model-management section and dialogs.
- **MUI `Collapse`/`Grow` ref fixes** and a repaired frontend build.

## 8. The CLI the fork owns

Upstream ships `guaardvark` (the `cli/llx` package). The fork keeps it and adds
its own command surface through a seam upstream's tree does not have —
`cli/llx/commands/_fork/`, thirty modules, most of them a command group or an
extension of one. Nothing here replaces an upstream command: a fork module either
declares a new group (`COMMAND_NAME` + `app`) or extends one of upstream's
(`audio`, `film-crew`, `music-video`, `settings`).

**Fifteen groups upstream does not have:**

```
api  approvals  cast  connections  content  guard  improve  infographic
llm  system-map  training  upscale  video-editor  websearch  wordpress
```

That closes the gap between the Studio and the terminal: `cast` drives the Cast
Library and LoRA training, `upscale` the upscaler, `infographic` and
`video-editor` their plugins, `training` the datasets, `websearch` research,
`wordpress` publishing, `llm` the cloud provider and its consent switch, and
`system-map` / `improve` the code-intelligence pages.

**Inside upstream's groups:**

- **`--dry-run` on the generators** — `images generate`,
  `videos generate|from-image|combine`, `audio music|sfx`, `generate image|csv`
  print the request they would send and send nothing.
- **`reproduce <id>`** — `images`, `videos`, `music-video`, `film-crew`, `audio`
  and `infographic` rebuild the exact request a recorded render used (the fork's
  issue #8), from the generation records the same work added to the main
  database. `--dry-run` shows the command it would run; `--yes` re-runs it.
- **`api request <METHOD> <PATH>`** — a guarded escape hatch, so every backend
  route is reachable even where no named command exists. Every attempt (allowed,
  refused, failed, dry-run) is appended to a local audit file, and `--dry-run`
  prints the verdict and the request without sending. `api routes` lists what is
  actually served.

**What keeps it honest** — this is the part worth copying if you maintain a fork
of your own:

- `cli/llx/commands/_fork/api_coverage.py` requires every backend API area to be
  either driven by a named command or declared `NOT_EXPOSED` with a reason. When
  upstream adds an area, `test_spec_parity.py` fails and names it, so the CLI
  cannot silently fall behind the backend. (This is how the 3.9.0 merge surfaced
  `image_to_3d`, `varkvid`, `update` and eight more.)
- Golden `--json` snapshots under `cli/tests/golden/`, with a coverage floor on
  `llx` in CI, so a renamed or dropped key breaks the build rather than a
  script downstream.
- Three test tiers — `unit`, `contract`, `e2e` — where the e2e tier boots the
  real Flask app in-process against a scratch database, so a smoke test proves
  the CLI and the backend agree without a port, a subprocess or a GPU.

## 9. Ops, MCP, and launch

- **Optional MCP server startup and cleanup** in the `start`/`stop` scripts.
- A `.codex-ready/` project-type catalog (cli-python, frontend-react,
  gpu-plugins-ml, monorepo, python-api).
- **Portable checkouts** — no absolute home paths in tracked files.
- A **Fork Branch Workflow** diagram and a **generation system block diagram**.
- **CI runs on `cloud-plus`**, the branch that carries the fork's work.

## 10. Getting it running

```bash
git clone -b cloud-plus https://github.com/Kwik-Dev/guaardvark.git
cd guaardvark
./start.sh
```

`./start.sh` creates `.env`, installs what it needs, applies migrations, and
brings up the backend, Redis, Postgres, and the plugin set. It serves the
**React production build**, compiled on the first start after an update (about
3 GB of memory); for live reload use `./start.sh --dev-server` or set
`GUAARDVARK_FRONTEND_SERVE=dev` in `.env`.

### The installer works, but it installs upstream by default

`install.sh` is upstream's, unmodified, and it is not fork-aware. Since 3.9.0 it
installs the **newest signed release tag** and checks that tag's signature — it
no longer clones the tip of `main`. Point it at the fork with both overrides:

```bash
GUAARDVARK_REPO_URL=https://github.com/Kwik-Dev/guaardvark.git \
GUAARDVARK_BRANCH=cloud-plus \
curl -fsSL https://raw.githubusercontent.com/Kwik-Dev/guaardvark/cloud-plus/install.sh | bash
```

What to know:

- **`GUAARDVARK_BRANCH` means "install this branch or tag instead of a verified
  release", and it is what makes this fork installable at all.** The fork's
  `origin` publishes **no release tags** (`git ls-remote --tags origin` is
  empty; upstream has 32), so without the variable the installer stops at
  *"Could not read the list of releases"* rather than quietly installing
  upstream. It fails loudly, which is the good outcome — but it will look like a
  network error if you are not expecting it.
- **With it, the branch is honoured on a fresh clone only.** A re-run of the same
  command does `git pull --ff-only` on the existing checkout. Move a checkout by
  hand instead: `git -C ~/guaardvark fetch origin && git -C ~/guaardvark checkout cloud-plus`.
- **Do not re-run it without `GUAARDVARK_BRANCH` over a `cloud-plus` tree.** That
  takes the release path (`update_release()`), which fetches the newest tag and
  leaves the checkout on a **detached HEAD** at that tag. For a fork install that
  is a silent move off `cloud-plus` onto upstream's code, cloud providers and
  all. Recovery: `git -C ~/guaardvark checkout cloud-plus`.
- **It shallow-clones** (`--depth 1`), so the `upstream/main..cloud-plus`
  commands above have no history to read. A plain `git clone` has full history.
- **Updating:** a release install updates itself (Settings → Updates, or
  `guaardvark update`). A branch install updates by re-running the same command
  — the `git pull --ff-only` above — or by a plain `git pull` in the checkout.
  Neither path moves you onto a release tag, which is what you want here.

### Fork defaults: `.env.cloud`

`start.sh` generates a bare `.env`. The fork's defaults — the cloud chat endpoint
and its consent pair, the memory gates, the ComfyUI opt-ins — live in the
committed sample:

```bash
cp .env.cloud .env      # placeholders only; fill in the values you need
```

Copy it rather than editing it, and never put a real credential into the tracked
`.env.cloud`.

**Verify the install** before trusting anything downstream:

```bash
B=${GUAARDVARK_URL:-http://localhost:5055}      # 5000 on Linux
curl -s $B/api/health                           # {"status":"ok", ...}
curl -s $B/api/plugins/status                   # per-plugin state map
curl -s $B/api/settings/profile                 # workstation | creator
```

`GET /api/plugins/status` matters: generation needs `comfyui`, voice/music/FX
need `audio_foundry`, upscaling needs `upscaling`, LoRA training needs
`lora_trainer`. A route whose plugin is off answers **503** — that is not a bug.

## 11. Key `.env` variables

The variables the fork's work touches, grouped by concern. A committed sample
lives at `.env.cloud`.

### Core / runtime

| Variable | Purpose |
|----------|---------|
| `GUAARDVARK_ROOT` | Repo root anchor; all storage/log/backup paths derive from it. |
| `GUAARDVARK_MODE` | Runtime mode: `default` or `test`. |
| `DATABASE_URL` | Postgres connection string. |
| `REDIS_URL` | Redis connection for Celery / sockets. |
| `SECRET_KEY` | Flask session/secret key. |
| `FLASK_PORT` / `VITE_PORT` | Backend and frontend ports. |

### LLM / cloud routing

| Variable | Purpose |
|----------|---------|
| `GUAARDVARK_DEFAULT_LLM` | Default chat model. |
| `GUAARDVARK_OPENAI_API_KEY` / `_BASE_URL` / `_MODEL` | OpenAI-compatible provider — used to point the chat brain at a hosted endpoint so no large LLM is held in local memory. `_BASE_URL` is **required** (no implicit `api.openai.com` default); the key is optional for local vLLM/Ollama. Configuring these is only the **capability** — the master switch and provider selection must also say yes. |
| `MISTRAL_API_KEY` | Optional Mistral provider (multi-provider escalation). No `GUAARDVARK_` prefix on the key — it is read as `MISTRAL_API_KEY` (`backend/config.py`); the model and base URL **are** prefixed. |
| `GUAARDVARK_MISTRAL_MODEL` / `GUAARDVARK_MISTRAL_BASE_URL` / `GUAARDVARK_MISTRAL_TIMEOUT` | Mistral model, endpoint and request timeout. |
| `GUAARDVARK_CLOUD_MODELS_ENABLED` / `GUAARDVARK_LLM_PROVIDER` | Pin the consent and provider from the environment (`true`/`false`; `ollama`/`openai`/`mistral`). Set, they win over the stored DB rows; unset, the Settings toggles decide and a fresh install stays fully local. |
| `OLLAMA_BASE_URL` | Ollama endpoint for vision analysis, embeddings, and the local-chat fallback. |
| `OLLAMA_API_KEY` | Bearer token for a remote/cloud Ollama endpoint. |
| `GUAARDVARK_EMBEDDING_MODEL` | Embedding model for RAG. |
| `GUAARDVARK_CLAUDE_API_ENABLED` / `_MODEL` / `_MAX_TOKENS` / `_TOKEN_BUDGET` / `_ESCALATION_MODE` | Optional "Uncle Claude" guardian / escalation. |
| `GUAARDVARK_ESCALATION_PROVIDER` / `_BASE_URL` / `_API_KEY` / `_MODEL` | Escalation provider for `smart`/`always` modes: `auto`, `anthropic`, or any OpenAI-compatible endpoint. |

### ComfyUI / image generation

All of these are upstream's since 3.6–3.9 except the one marked *fork-only*.

| Variable | Purpose |
|----------|---------|
| `GUAARDVARK_COMFYUI_DIR` | ComfyUI shared model home (e.g. `~/ComfyUI-Shared`). |
| `GUAARDVARK_COMFYUI_URL` | ComfyUI endpoint (default `http://127.0.0.1:8188`). |
| `GUAARDVARK_COMFYUI_VENV` | ComfyUI virtualenv path. |
| `GUAARDVARK_COMFYUI_IDLE_TIMEOUT` | Idle timeout before ComfyUI is freed (video router only). |
| `GUAARDVARK_COMFYUI_MODEL_FREE_DELAY_S` | **Fork-only.** Idle seconds before ComfyUI's resident models are unloaded via `POST /free` (default `120`; `0` disables). Distinct from the idle *timeout* above, which stops the server. |
| `GUAARDVARK_COMFYUI_ENGINE_CACHE_TTL` | Seconds to cache the live `/object_info` engine list (default `5`). |
| `GUAARDVARK_COMFYUI_LORAS_DIR` | Path to the running ComfyUI's `models/loras`, where Cast LoRAs are symlinked. |
| `COMFYUI_OUTPUT_DIR` | ComfyUI output directory. |
| `GUAARDVARK_ZIMAGE_USE_COMFYUI` | Opt-in flag routing Z-Image through ComfyUI instead of the CUDA-only offline path. Required on Apple Silicon. |
| `GUAARDVARK_ZIMAGE_UNET` / `_CLIP` / `_CLIP_TYPE` / `_VAE` | Z-Image ComfyUI graph assets. |
| `GUAARDVARK_ZIMAGE_SAMPLER` / `_SCHEDULER` | Z-Image sampler/scheduler. |
| `GUAARDVARK_ZIMAGE_SHIFT` | Flow-matching shift (default `3`). |
| `GUAARDVARK_ZIMAGE_CFG` | CFG used when requested guidance is below 1.0 (default `1.0`). |

### RunPod / LoRA training

| Variable | Purpose |
|----------|---------|
| `GUAARDVARK_RUNPOD_API_KEY` | RunPod API key for the remote LoRA trainer. |
| `GUAARDVARK_RUNPOD_ENDPOINT_ID` | RunPod serverless endpoint id. |
| `GUAARDVARK_RUNPOD_MAX_JOB_SECONDS` | Hard ceiling for a training job. |
| `GUAARDVARK_RUNPOD_POLL_INTERVAL` | Poll interval while waiting on a job. |
| `GUAARDVARK_RUNPOD_OUTPUT_BUCKET` | S3/R2 bucket for training artifacts. |

### Whisper / audio

| Variable | Purpose |
|----------|---------|
| `GUAARDVARK_USE_WHISPER_SERVER` | Opt-in flag to route STT through an external `whisper.cpp` server. |
| `GUAARDVARK_START_VOICE_STACK` | Opt-in flag to let the Discord plugin bring up the external pi-omni voice stack. |
| `GUAARDVARK_WHISPER_SERVER_BIN` | Path to the `whisper-server` binary. |
| `GUAARDVARK_WHISPER_SERVER_MODEL` | Path to the whisper model. |
| `GUAARDVARK_WHISPER_SERVER_PORT` / `_URL` | Server port and URL. |

### Video / GPU / Ollama

| Variable | Purpose |
|----------|---------|
| `GUAARDVARK_VIDEO_BACKEND` | Which AI video backend renders: `auto` (default), `comfyui`, or `offline` (diffusers). `ffmpeg` is **not** a value — the FFmpeg still-to-video path is its own route (`POST /api/batch-video/ffmpeg/stills`) and its own input mode on the Video Gen page, and needs no backend choice. |
| `GUAARDVARK_GPU_IDLE_TIMEOUT` / `_EVICTION_GRACE` / `_QUALITY_TIER` | GPU eviction and quality tiering. |
| `GUAARDVARK_SWAP_HARD_MAX_GB` | Raise the swap hard-block threshold (default `8` GB). |
| `GUAARDVARK_CHAT_KEEP_ALIVE_CPU` / `_GPU`, `GUAARDVARK_EMBED_KEEP_ALIVE_CPU` / `_GPU` | Model keep-alive controls. |
| `GUAARDVARK_MCP_ENABLED` / `_SERVERS` / `_TIMEOUT` | MCP server configuration. |
| `OLLAMA_KEEP_ALIVE` / `_MAX_LOADED_MODELS` / `_NUM_CTX` / `_NUM_PARALLEL` / `_KV_CACHE_TYPE` / `_FLASH_ATTENTION` | Ollama tuning when a local model is used. |

Storage directories (`GUAARDVARK_STORAGE_DIR`, `_OUTPUT_DIR`, `_UPLOAD_DIR`,
`_CACHE_DIR`, `_LOG_DIR`, `_BACKUP_DIR`, `_CONTEXT_DIR`) all derive from
`GUAARDVARK_ROOT`.

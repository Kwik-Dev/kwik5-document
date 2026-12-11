---
title: "Generate: an image"
weight: 2
---

A worked example, not a summary. Every file and number below is in the public book
[`Kwik-Dev/biscuit-comes-home`](https://github.com/Kwik-Dev/biscuit-comes-home), and the provenance is
recorded beside each artefact, so you can open the source and check the claim. **Nothing here has to be
generated to follow it** — page 2's plate is committed, and its md5 is written down.

| door | state | cost |
| --- | --- | --- |
| `kwik script run render_pages` → your Guaardvark | **Available** | free, your own GPU (D2) |
| Guaardvark HTTP/MCP directly (`generate_image`) | **Available** | free |
| `kwik cloud render --kind plate` (cloud `cast_render`) | **Available** | 2 credits per image (D13) |

The paid door is capacity, never the only door: local generation is free and offline, and the cloud is
taken when this machine cannot do it in time (D14).

{{<img src="./img/generate_plate.jpg" width="800" class="popup-image">}}

The plate this page is about: `Photoshop/biscuit/p2/art/bg.png`, the farmhouse porch with **no
characters in it**, reduced to 1200 × 800 for this page. The 1920 × 1280 original is in the repository,
and its md5 is checked at the end of this page.

## The model carries the prompt

`Photoshop/biscuit/p2/page.model.md` is the technical model for one page, generated from the Fountain
script. It holds the prompt, the render settings, the cast, and the provenance line:

```text
- model: zimage-turbo · style: artistic · auto_enhance: false
- subject_ids: [15, 16] · size: 1536x1024 → upscale 1920x1280 → bg 2776x1440
- triggers applied by the backend, never typed by hand: biscuit_v1, ellie_v1
```

Two blocks are prompts, and they are not interchangeable:

| block | sent with | produces |
| --- | --- | --- |
| `## Prompt` | `subject_ids: [15, 16]` — the cast LoRAs | a composite image with the characters in it |
| `## Plate Prompt` | `subject_ids: []` — no cast | the **background plate**, characters removed |

Page art here is layered, so the plate is the one that becomes `art/bg.png`; the characters arrive as
sprites, keyed. That is why the plate prompt says *setting only* and names no characters: a character
LoRA id on a plate render would put a second Biscuit in the wallpaper.

Plate plus sprites is the page the reader sees — the characters here are *not* part of the render above,
they are keyed sprites placed on it, and the caption is a layer:

{{<img src="./img/generate_page.jpg" width="384" class="popup-image">}}

That is the committed `Photoshop/biscuit/p2/thumbnail.jpg` at 384 × 256, the only full view of the
composed page in the repository (the layered `.psd` and the per-layer PNGs are derived and gitignored).

## The request

`kwik script run render_pages p2` is the whole thing — read the model, submit, poll, install. To see
exactly what would be sent without spending a GPU-second (this prints and renders nothing, even when
the art already exists):

```bash
kwik script run render_pages p2 --force --dry-run
```

The body it builds, over Guaardvark's batch route `POST /api/batch-image/generate/prompts`:

```json
{
  "prompts": ["<the page.model.md ## Plate Prompt block>"],
  "model": "zimage-turbo",
  "style": "artistic",
  "width": 1536,
  "height": 1024,
  "auto_enhance": false,
  "negative_prompt": "text, lettering, watermark, signature, logo, title, words, letters, duplicate characters, extra limbs, deformed hands",
  "subject_ids": [],
  "display_name": "<book.yaml book> p2"
}
```

`subject_ids` is parsed from `- Cast: <n>` lines under `## Characters`, and only *character* ids go to
the backend: an environment subject has no LoRA and no trigger, so passing its id makes the cast
pipeline reject the request outright. The triggers (`biscuit_v1`, `ellie_v1`) are never typed into a
prompt — the backend applies them from the id.

The reply is a batch id, not an image:

```text
  p2: batch Batch_… 1536x1024 model=zimage-turbo style=artistic auto_enhance=False subject_ids=[]
    Batch_…: processing 0/1
    Batch_…: completed 1/1
```

Polling is `GET /api/batch-image/status/<batch_id>`; the pipeline stops on `completed`, `complete`,
`failed` or `cancelled`, and treats anything not `completed` as a failure rather than a slow success.
From an agent, the same submit-and-poll is `generate_image` plus `get_generation_status`.

## Watching it run: `kwik cloud wait`

The cloud door is two commands — submit, then watch:

```bash
kwik cloud render --book biscuit --page p2 --kind plate --scene /tmp/render-scene.json
kwik cloud wait <job_id>
```

`render` returns as soon as the job is queued, because a render outlives any sane HTTP request. What
the second command prints is the worker's own account of the work, not a spinner over a poll:

```text
job_memwh4bbf07368e9  queued 0:06
job_memwh4bbf07368e9  warming 0:26 · pipeline
job_memwh4bbf07368e9  rendering 0:38 · step 1/9
job_memwh4bbf07368e9  rendering 0:41 · step 3/9
job_memwh4bbf07368e9  rendering 0:45 · step 6/9
job_memwh4bbf07368e9  rendering 0:48 · step 8/9
job_memwh4bbf07368e9  uploading 0:51
 ok job_memwh4bbf07368e9 settled in 0:55 · 2 credits
    output: https://kwik5-cloud-api-stage.kwiksher.workers.dev/art/job_memwh4bbf07368e9.png
```

That log is one real stage render (`docker.io/kwiksher/kwik-render:92eebba`, 2 credits), not an
edited mock-up. Read it in four parts:

| line | what the worker is doing | can it be counted? |
| --- | --- | --- |
| `queued` | the job is in Runpod's queue and no worker has picked it up | no — the clock is the only signal |
| `warming · pipeline` | a cold worker is loading the model; 12.5 GB of weights is 20–35 s here | no — the shard count belongs to `transformers`, which exposes no callback |
| `rendering · step k/N` | the sampler's own step counter, `N` = the steps the model asked for (9 for `zimage-turbo`) | yes — this is the percentage |
| `uploading` | the PNG is being written to the bucket | no |
| `settled · 2 credits` | the ledger charged, `output` is the artifact | — |

The numbers come from the worker, not from the CLI's guesswork: as it runs, the worker writes a small
`progress/<job_id>.json` (`stage`, `label`, `done`, `total`, a UTC timestamp) into the job's own
artifact bucket, and `GET /v1/jobs/<id>` returns the last one it wrote while the job is open. A
progress object that has not moved for 30 s is called out (`(no progress 96s)`), which is the one thing
a clock cannot tell you.

At a terminal the line is rewritten in place, so the elapsed time ticks without filling the scrollback.
Piped — into a log file, `tee`, or CI — the same command prints one line per stage or step, which is
the form above. For a machine, `--json` emits one event per poll and a final `done`:

```json
{"event":"progress","job_id":"job_memwh4bbf07368e9","stage":"rendering","label":"step","done":6,"total":9,"elapsed_s":45}
{"event":"done","job_id":"job_memwh4bbf07368e9","state":"settled","credits_charged":2,"output_url":"…"}
```

> **Which endpoint this is.** The log above is the **stage** environment on
> `docker.io/kwiksher/kwik-render:92eebba` — that is the host in `output`. Production's endpoint
> carries its own tag, so its `output` host differs, and until it is moved to the same build its
> `wait` prints the state word and the clock without a step counter. `warming` is the one number that
> varies most between machines: `idle_timeout` is 20 s, so a book rendered page after page pays for the
> model once, not once per page.

## The plate is a crop, not a stretch

The page frame is 1920 × 1280; the plate the device sees is 2776 × 1440. There are two ways to get
from one to the other, and only one of them is honest:

- invent the extra 428 px / 80 px by mirroring or extending — every invented band is a repetition of
  pixels the reader can already see, and mirror *tiling* is how the "second cottage" defect happened;
- enlarge the approved composition **once**, then crop both sizes out of the same enlargement.

`kwik script run upscale_plates` does the second, and it is deterministic:

```text
art/bg.png       1920x1280               the page frame, as rendered
art/bg-large.png 2776x1852               one enlargement — the smallest even-height source whose
                                         centre 2776x1440 still contains the full page frame
png/bg.png       2776x1440               centre crop of bg-large.png — the bleed plate
                                         page plate 1920x1280 = its own centre, pixel for pixel
```

Both sizes are concentric crops of the same larger source, so the overscan is real pixels of the
approved art and nothing repeats. `bg-large.png` and `png/` are derived and gitignored: regenerate
them, do not expect them in the repository.

## Check it yourself

The plate in the repository is the render, byte for byte:

```bash
curl -sSLO https://raw.githubusercontent.com/Kwik-Dev/biscuit-comes-home/main/Photoshop/biscuit/p2/art/bg.png
ls -l bg.png     # 3748705 bytes
md5 bg.png       # c641035fe5fee208e3d0789224a0e391   — the md5 page.model.md records
```

`Scripts/asset_gate.py` proves the rest of the chain: the PSD's `bg` layer and the PNG the Simulator
actually loads must both hash to `png/bg.png`, so a plate that was edited in one place and not the
other fails the build instead of shipping.

## Where this goes next

- the cloud render door, and what 2 credits buys: [The cloud](https://kwiksher.com/cloud-sandbox/guides/03-cloud/)
- the pipeline's own gates and build: [Building a repository by hand]({{% relref "/oss/build" %}})
- where the model this page reads comes from: [One script, every asset]({{% relref "/tutorial/generate_pipeline" %}})
- identity that makes `subject_ids: [15, 16]` mean *this* girl and *this* puppy:
  [Generate: a Cast LoRA]({{% relref "/tutorial/generate_lora" %}})

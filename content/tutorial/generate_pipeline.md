---
title: "One script, every asset"
weight: 1
---

The four pages that follow each start from a file that already exists: a technical model, a request body,
an audio declaration, a cast id. This page is the layer underneath them — **one authored script**, and
everything else derived from it. In `biscuit-comes-home` that chain is the whole book: eleven pages, two
PSDs each, ten video stories, all of it traceable to `Scripts/book.fountain`.

Nothing here has to be run to be followed. Every file named below is committed, and
`Scripts/build_book.sh --check` is the proof that the tree on disk is exactly what the sources produce.

## Two authored files, not eleven

| file | owns | read by |
| --- | --- | --- |
| `Scripts/book.fountain` | the scene, its action line, the `@cast` tags, and the page metadata in an HTML comment | `fountain2pages` |
| `Scripts/book.video.yaml` | the beat, what moves, the camera, the duration, which takes are green-screen | `video_stories` |

Everything a reader sees — prompt, geometry, caption text, cast identity, audio declaration, both the
Photoshop document and the Lua — is derived from those two. The art direction clause every prompt ends
with is written once too: in a `kwik new` project it is `book.yaml`'s `art_direction:`, read by
`fountain2pages` through `book_config`; `biscuit-comes-home` predates that file, so its copy carries the
same clause as a constant in its own `Scripts/fountain2pages.py`. Either way it is one string, and no
page owns a private copy of it.

## What a Fountain scene looks like when it becomes a page

```text
EXT. FARMHOUSE PORCH - DAY

<!-- page: p2 | spread: 2 | caption: Then the grass rustled, and a little golden puppy came bounding out, straight toward her. | plate: wide view, the cottage close on the left, open foreground for the action -->

@ellie stands before @porch, smiling with surprise; @biscuit bounds toward her
through the grass, ears flying, tail wagging.
```

Four conventions carry the entire page:

| convention | becomes |
| --- | --- |
| one scene = one page turn = one spread | the page id and its order in the book |
| `@tag` is the only place identity is expressed | the Cast ids sent as `subject_ids`, and their LoRA triggers |
| the action line is the illustration brief | the scene paragraph of the prompt |
| the HTML comment | `page:`, `spread:`, `caption:` (typeset as its own layer, never burned into the art), `plate:` (the plate brief) |

A `SFX:` or `MUSIC:` line in a scene becomes an entry in that page's audio declaration. Dialogue is
printed text, so it lives in `caption:` — which is also the narration, read aloud.

## One pass in, three files out

```bash
kwik script run fountain2pages            # write the per-page sources
kwik script run fountain2pages --check    # exit 1 if they are stale
```

For every scene, `Photoshop/biscuit/<page>/` gains:

| file | holds | who reads it next |
| --- | --- | --- |
| `page.model.md` | the prompt, the plate prompt, `Cast: <n> · Trigger: <t>` per character, the render settings (`model`, `style`, `auto_enhance`, `negative`, the size chain), and the provenance line | `render_pages` when rendering, you when checking |
| `page.layers.yaml` | the layer stack in PSD pixels: `bg` plus one layer per character plus the caption | `create_layered_psd` **and** `layers2lua` |
| `page.audios.yaml` | narration and SFX declarations, by the exact name the runtime will use | `render_audio` |

This is why the image page could quote a prompt without inventing one: the prompt *is* `page.model.md`, and
that file is generated. **Edit the Fountain, not the model** — re-running `fountain2pages` is a diff against
what the page says, so a hand edit is either overwritten or shows up as drift in `--check`. The one input a
model cannot derive is the art itself: a page's background is `art/bg.png` if a render exists, otherwise the
frozen V1 art, and the model records the md5 of the plate it points at so a swapped background is caught.

## One YAML, two tracks that cannot drift

`page.layers.yaml` is read twice, on purpose: once to build the Photoshop document, once to emit the Lua.
A page that looks right in Photoshop and wrong in the Simulator is then a bug in one script, not a
disagreement between two hand-maintained files.

```yaml
canvas: { width: 1920, height: 1280, scale: 0.25 }
provenance: rendered art zimage-turbo -> 1536x1024 -> upscale 1920x1280
layers:
  - name: bg
    image: Photoshop/biscuit/p2/art/bg-large.png
    x: 960
    y: 640
    width: 2776
    height: 1440
    crop: { top: 206, bottom: 206 }
  - name: ellie
    image: Photoshop/biscuit/_sprites/ellie.png
    x: 974
    y: 718
    width: 522
    height: 696
    fit: contain
```

The geometry contract is short and it is enforced by the scripts, not by attention:

| rule | why |
| --- | --- |
| `x` / `y` are the layer **centre**, not the top-left | every placement in the book is written that way |
| PSD pixels are 4× the plugin's 480 × 320 design space (`scale: 0.25`) | `layerProps` are PSD pixels verbatim; the runtime scales |
| page canvas 1920 × 1280, `bg` layer 2776 × 1440 | 428 px wider and 80 px taller on each side — negative PSD bounds are normal and never clamped |
| no `xScale` / `yScale`, ever | the guard clamps `1 → 0.25`, which is what once made ten prop permutations render identically |

```bash
kwik script run create_layered_psd Photoshop/biscuit/p2/page.layers.yaml   # → page.psd + png/<layer>.png
kwik script run layers2lua --all                                          # → components/<page>/layers/*.lua
kwik script run psd_thumbnails                                            # the panel's file-list preview
```

The `bg` layer's `crop: {top: 206, bottom: 206}` is the crop from the *one* enlargement described on the
image page: 2776 × 1852 → 2776 × 1440, so the bleed is real pixels of the approved art. `layers2lua` is the
headless replacement for the exporter's publish step — same YAML, same numbers, no Photoshop open.

## Video is a second derivation of the same script

`Scripts/book.video.yaml` adds only what a *moving* frame needs, and never repeats a character
description — the Fountain still owns story, caption and cast:

```yaml
stories:
  - id: p2
    name: biscuit-bounds-out
    duration_s: 4.0
    camera: "locked off, a hair of handheld settle, no pan"
    motion: >-
      the grass rustles and parts, then Biscuit bounds out of it straight toward
      Ellie — three or four bounding strides, ears flying, tail wagging hard …
    keying: none
```

```bash
kwik script run video_stories --frames    # stories.yaml, plan.json, requests/*.json, frames/*.png
kwik script run video_stories --check     # exit 1 if any of it is stale
```

Four derived things, all committed: `stories.yaml` (the resolved prompts), `plan.json` (order, timing,
master), `requests/<id>.json` (a ready-to-POST body per shot) and `frames/<id>.png` (the 16:9 reference
frame for image-to-video). That reference frame is why the video page's numbers look the way they do: the
page is 3:2, every installed video model declares 16:9 with a 6 % reshape tolerance, so the frame is
re-composed on the bleed plate rather than cropped out of the approved art.

## The build is a proof, not just a rebuild

`Scripts/build_book.sh` is nine steps, and three of them write nothing — they check:

| step | does | proves |
| --- | --- | --- |
| 1 | `upscale_plates` | the crop basis for the bleed exists |
| 2 | `fountain2pages` | models and YAML match the Fountain |
| 3 | `create_layered_psd` | the PSD and per-layer PNGs match the YAML |
| 3b, 3c | model pass again, `psd_thumbnails` | the plate md5s settle; the panel preview is not stale |
| 4 | `layers2lua` | the Lua matches the same YAML |
| 5 | `frame_proof` | every layer sits inside the 480 × 320 frame with the 107/20 bleed |
| 6 | `render_audio --check` | every declared audio file exists |
| 7 | `asset_gate` | installed PNGs are byte-identical to their sources, and each PSD's `bg` layer hashes to `png/bg.png` |
| 8 | `overscan_check` | the invented band is a crop of a larger source, not a reflection |
| 9 | `video_stories --frames` | the video track matches the Fountain plus `book.video.yaml` |

```bash
Scripts/build_book.sh            # rebuild everything
Scripts/build_book.sh --check    # write nothing; non-zero on any drift
```

`--check` is the gate worth copying into a project: it turns "the tree looks right" into an exit code,
which is the only version of that claim an agent can verify. The same scripts are what `kwik` ships, so
the whole sequence runs without a checkout of the book's `Scripts/` — `kwik script run <name>` materialises
its embedded set (47 scripts) and runs it with the project root as the working directory.

## Where each piece is written up in detail

- the render half of step 2: [Generate: an image]({{% relref "/tutorial/generate_image" %}})
- the video derivation: [Generate: a video clip]({{% relref "/tutorial/generate_video" %}})
- the cast ids the tags become: [Generate: a Cast LoRA]({{% relref "/tutorial/generate_lora" %}})
- the repository this is all in: [Building a repository by hand]({{% relref "/oss/build" %}})

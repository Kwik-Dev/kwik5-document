---
title: "Generate: sound effects"
weight: 4
---

This is the shortest page in the set because the honest answer is short: **there is no sound-effect
generator in Kwik, local or cloud.** SFX in a book come from a file you supply. Everything below is
either a decision that has no code behind it yet, or a workaround you can use today.

| door | state | notes |
| --- | --- | --- |
| `kwik sfx`, `kwik music`, `kwik cloud tts` | **Decided, not built** | the verbs do not exist; `kwik help` does not list them |
| curated CC0 SFX library, chosen in `kwik setup` | **Decided, not built** | D15 says the default is a library; `kwik setup` currently asks about four toolchain binaries and nothing about media |
| cloud SFX | **Open** | the cloud never generates SFX in v1 (D15); no `sfx` tool is catalogued |
| local Stable Audio Open, through Guaardvark's Audio Foundry | **Available**, opt-in | 47 s cap, 44.1 kHz; CUDA, or MPS behind `AUDIO_FOUNDRY_SAO_MPS=1` |
| narration (Kokoro TTS, `/generate/voice`) | **Available** | local, free: `kwik script run render_audio --generate` |
| a WAV you drop in yourself | **Available** | today's answer for every book |

## What the reference book actually has

`biscuit-comes-home` page 2 declares two audio files in
`Photoshop/biscuit/p2/page.audios.yaml`, and the pipeline generated exactly one of them:

```yaml
- name: narration_p2.wav
  description: Then the grass rustled, and a little golden puppy came bounding out, straight toward her.
- name: sfx_p2_grass_rustling_small_paws_drumming.wav
  description: grass rustling, small paws drumming
```

`page.model.md` is blunt about the second one: **not generated** — *"placeholder: the SFX/music backend
is CUDA-only on this machine; declared for phase 3"*. That is the whole story of SFX in a Kwik book: the
declaration is real, the file is a placeholder, and nothing fabricates it. A book with a missing SFX does
not fail the build; it plays quieter than intended, which is why the placeholder is written down instead
of silently dropped.

## Narration is the audio path that exists

```bash
kwik script run render_audio --generate   # render every page's missing narration
kwik script run render_audio --check      # verify every declared narration file exists
```

It reads `page.audios.yaml`, sends the narration text to Guaardvark's Audio Foundry (Kokoro TTS,
`/generate/voice`), and writes the file under the exact name the YAML declares into
`Solar2D/App/<book>/assets/audios/`. Format: **WAV, mono PCM** — no lossy step, because Solar2D loads it
directly. SFX and music entries in the same file are *reported*, never invented.

## Generating one yourself, if you have the card

Stable Audio Open is the local generator that exists (D15). It runs behind Guaardvark's Audio Foundry,
caps at **47 s**, and is deliberately **not** on the default path:

- its Community Licence is revenue-capped rather than OSI;
- a commodity one-shot is better served by a sample library than by a different-sounding door on every
  take;
- requiring no GPU is what keeps "install nothing" a real answer for a book.

On Apple Silicon it is experimental and off: set `AUDIO_FOUNDRY_SAO_MPS=1` to try it, and expect the
pipeline not to use it. Music beds are a separate matter and are metered like narration — 1 credit per
started minute, ACE-Step, 240 s cap (D15).

## What to do today

Put the file where the runtime looks for it, and declare it:

1. drop `sfx_p2_grass_rustling.wav` into `Solar2D/App/<book>/assets/audios/` — **WAV one-shots, ≤ 3 s**
   (the format rule in [Media specs](https://kwiksher.com/cloud-sandbox/guides/05-media-specs/));
2. declare it per page in `Photoshop/<book>/<page>/page.audios.yaml`, with the name the runtime will use
   and a one-line description of the sound;
3. re-run the build so the declaration reaches the emitted page, and check with
   `kwik script run render_audio --check`.

A CC0 sample library is a perfectly good source for that file, and it is what D15 intends to ship as the
default — the difference between now and then is the menu, not the format.

## Where this goes next

- the format and duration rules for every media class:
  [Media specs](https://kwiksher.com/cloud-sandbox/guides/05-media-specs/)
- the local backend that would generate it: [Guaardvark]({{% relref "/oss/guaardvark" %}})
- what the pipeline does with a declared-but-missing file:
  [Building a repository by hand]({{% relref "/oss/build" %}})

# Kwik 5 — documentation

The manual for **Kwik Exporter** (the Photoshop UXP plugin), **Kwik Plugin** (the Solar2D
runtime and its editor) and the **Kwik CLI**. Hugo + [Relearn](https://github.com/McShelby/hugo-theme-relearn),
one source tree, two publish targets.

This is the source. [`kwiksher/kwik5docs`](https://github.com/kwiksher/kwik5docs) is the built
HTML of the public fallback; never edit it.

## Build

```bash
hugo server                      # → http://localhost:1313/
hugo --minify                    # → public/   (baseURL from hugo.toml: localhost)
```

Both published targets differ **only** by `baseURL`, passed at build time:

```bash
# public fallback — GitHub Pages, deployed by CI from a tag
hugo --minify --baseURL https://kwiksher.github.io/kwik5docs/

# behind the beta gate of the product site
hugo --minify --baseURL https://kwiksher.com/cloud-sandbox/reference/
```

Never rewrite URLs after the build. Relearn's search index, asset fingerprints and the
previous/next navigation all derive from `baseURL`; a post-build `sed` produces a site that
looks right and searches wrong.

## Layout

| path | what |
|---|---|
| `content/` | the manual, one directory per area — `get_started/`, `essentials/`, `kwik_exporter/`, `kwik_editor/`, `kwik_CLI/`, `tutorial/`, `reference/`, `advanced/`, `ai/`, `dev/`, `tools/`, `workflow/` |
| `content/**/img/` | images live next to the page that uses them — see the shortcode note below |
| `layouts/shortcodes/img.html` | the `{{< img >}}` shortcode used ~530 times. It resolves `../img/<basename>`, so an image must sit in an `img/` directory beside its page. Moving a page means moving its images with it. |
| `hugo.toml` | the only config: theme module, markup, Relearn params, menus |
| `go.mod` | the theme pin (Hugo module). Upgrade on purpose: `hugo mod get …@<commit>` |
| `static/` | the last few hand-written CSS/JS/logo files |

## What may live in `content/`

`hugo.toml` mounts `content/` with a whitelist (`*.md`, `*.png`, …). It is load-bearing:
the tree was accumulated over years and contains stray artefacts — a saved HTML page, a
`.jsx` component — and Hugo 0.166 refuses to parse content `.html` at all, so without the
mount filter the build dies on `content/ai/cms.html`. Widen the list deliberately, not
casually.

## Editing rules

- **`content/` is the document.** Nothing here is generated except the site.
- One page, one `.md`; front matter carries `title`, `weight`, optionally `chapter`.
- Images: `img/` beside the page, referenced as `{{< img src="../img/foo.png" >}}`.
- No internal links to the build output, and no absolute `/`-rooted links — they break under
  the `/cloud-sandbox/reference/` prefix.

## Japanese (`/ja/`)

English keeps every URL and Japanese lives beside it at `/ja/` (`decisions.md` D24 in
`Kwik-Dev/kwik5-siteground`). Translation is **by filename**: `page.ja.md` sits next to `page.md`,
so the page keeps its directory, its `../img/` references and its place in the tree, and an
untranslated English page needs no rename at all.

- Front matter on a translated page: Japanese `title`, the **same `weight`** as English
  (`ordersectionsby = 'weight'`), plus the record the checks read — `translation: pending|machine|human`, `source_hash`, `translated_model`, `translated_at`. Never hand-edit `source_hash`: it is
  the hash of the English body the translation was made from.
- `scripts/check-pairs.py` fails on a missing page in a must-translate section, a stale page (the
  English body changed), a weight mismatch, or a heading count that drifted. It needs no model.
  `--coverage` prints the per-section table; `--strict` also fails on `translation: pending`.
- The translation tool lives in `Kwik-Dev/kwik5-guides` (`translate/md.py`) and is run against this
  tree — it is not vendored here, and the check above deliberately shares no state with it:

  ```bash
  cd ../kwik5-guides && python3 translate/md.py \
      --src ../kwik5-document/content --dst ../kwik5-document/content --suffix .ja --lang ja
  ```

  A page with no translation is published as `translation: pending` — the English body under a
  banner — because a page that silently disappears from the Japanese sidebar is worse than one that
  says, in Japanese, that it is not translated yet. `layout` renders both banners from front matter;
  see `layouts/partials/content-header.html`.

## Licence

MIT, see `LICENSE`. The theme is MIT and belongs to its authors — see `NOTICE`.
Image provenance is tracked separately; do not assume every screenshot in `content/` is
covered by the MIT grant (see `NOTICE`).

## Contributing a page

The manual is Markdown under `content/`, built with Hugo and the
[Relearn](https://github.com/McShelby/hugo-theme-relearn) theme, which is a **Hugo module pinned in
`go.mod`** — upgrade it on purpose with `hugo mod get …@<commit>`, not by vendoring a copy.

```bash
hugo server                                  # → http://localhost:1313/
hugo --minify --baseURL https://kwiksher.github.io/kwik5docs/
```

Two published targets, and they differ only by `baseURL`; every internal link is relative for that
reason. `NOTICE` credits the theme and the vendored images that are not ours.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).
Questions about *using* Kwik belong in the manual: https://github.com/Kwik-Dev/kwik5-document. A vulnerability goes
to [`SECURITY.md`](SECURITY.md), never to a public issue.

## Licence

MIT — see [`LICENSE`](LICENSE). Everything the customer runs is free and open source (D2). The paid
product is **Kwik Cloud**: GPU time and the credit ledger, the one part a laptop cannot fake (D3).

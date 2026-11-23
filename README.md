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

## Licence

MIT, see `LICENSE`. The theme is MIT and belongs to its authors — see `NOTICE`.
Image provenance is tracked separately; do not assume every screenshot in `content/` is
covered by the MIT grant (see `NOTICE`).

# Contributing to the manual

## Set up

```bash
git clone https://github.com/Kwik-Dev/kwik5-document && cd kwik5-document
hugo server           # → http://localhost:1313/
```

Hugo 0.166 extended. The theme arrives as a Hugo module (`hugo mod download` happens inside `hugo
server`); Go is not needed unless you are bumping the pin.

## Rules that bite

* **One subject per page**, and the page says which Kwik version it describes.
* **Every command in the manual is one that runs.** If a feature is gone (D19 retired the template's
  `Scripts/`), the page is rewritten, not annotated.
* **The table lint is real.** A table without a delimiter row renders as a paragraph of pipes and
  Hugo exits 0 — check the rendered page, not the build.
* **Images:** optimise before committing, and credit anything not ours in `NOTICE`.

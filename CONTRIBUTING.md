# Contributing to the manual

## Set up

```bash
git clone https://github.com/Kwik-Dev/kwik5-document && cd kwik5-document
hugo server           # → http://localhost:1313/
```

Hugo 0.166 extended. The theme arrives as a Hugo module (`hugo mod download` happens inside `hugo
server`); Go is not needed unless you are bumping the pin.

## Branches

- **`develop` is the integration branch.** Open every pull request against it. This is also the
  repository's default branch, so a new pull request picks it without being told.
- **`main` is the released state.** It moves only when `develop` is merged into it, and it is what
  `Kwik-Dev/kwik5-siteground` builds: `deploy/reference.lock` pins a `main` commit, and that is how
  the manual reaches `/cloud-sandbox/reference/`. Do not open a pull request against `main`.
- A branch that is not ready for `develop` is still a branch — keep the work there rather than on
  either long-lived branch.

## Rules that bite

* **One subject per page**, and the page says which Kwik version it describes.
* **Every command in the manual is one that runs.** If a feature is gone (D19 retired the template's
  `Scripts/`), the page is rewritten, not annotated.
* **The table lint is real.** A table without a delimiter row renders as a paragraph of pipes and
  Hugo exits 0 — check the rendered page, not the build.
* **Images:** optimise before committing, and credit anything not ours in `NOTICE`.

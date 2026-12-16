---
title: "Installing kwik"
chapter: true
weight: 1
translation: pending
translation_note: English body; Japanese pending
---

Three ways to get the `kwik` binary. A released binary needs no Go toolchain.

## Released binary

```bash
curl -fsSL https://raw.githubusercontent.com/Kwik-Dev/kwik5-CLI/main/install.sh | sh
```

`install.sh` detects the host (`uname`) and downloads
`kwik_<version>_<os>_<arch>.tar.gz` from GitHub Releases. Pin a version or choose the
directory with environment variables:

```bash
KWIK_VERSION=0.1.0 KWIK_INSTALL_DIR=$HOME/.local/bin sh install.sh
```

On Windows, run this **inside WSL** and read
[Windows (WSL)]({{% relref "/kwik_CLI/windows_wsl" %}}) first: it installs the Linux
build, and the Simulator it has to drive is the Windows one.

## `go install`

```bash
go install github.com/Kwik-Dev/kwik5-CLI/cmd/kwik@latest
```

## From a checkout

```bash
cd kwik5-CLI
go build -o kwik ./cmd/kwik

K=$PWD/kwik    # shorthand used throughout these pages
```

## Release and CI

Releases are built by **GoReleaser** on a `v*` tag
(`.github/workflows/release.yml`), which produces `kwik_<version>_<os>_<arch>.tar.gz`
for macOS (amd64 / arm64) and Linux, plus `checksums.txt`. The binary is a single
static build (CGO off).

CI (`.github/workflows/ci.yml`) runs `go build`, `go vet`, `go test ./...` and
`./kwik test` on every push and pull request.

> A **Homebrew tap** is not set up yet — it needs a separate repository. The
> `.goreleaser.yaml` has the place for a `brews:` block.

## Next

- [Install & Setup]({{% relref "/introduction/kwik_CLI" %}}) — verify the install with `version` and `doctor`
- [Creating a project]({{% relref "/kwik_CLI/new" %}}) — the first thing to run
- [Utilities]({{% relref "/kwik_CLI/utilities" %}}) — `kwik install`, which installs the *plugin* into a project

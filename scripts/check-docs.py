#!/usr/bin/env python3
"""The manual's own checks: broken tables, and internal links that go nowhere.

The manual is published as `https://kwiksher.com/cloud-sandbox/reference/` by
`deploy/site.sh` in `Kwik-Dev/kwik5-siteground`, which builds this repository from
the commit `deploy/reference.lock` pins. That makes two kinds of mistake expensive,
because they are only visible to a reader of the published page:

  1. **a markdown table that is not a table** — a header with no delimiter row, or a
     delimiter with the wrong number of columns. Hugo exits 0 and renders a
     paragraph of pipes. (The same rule `deploy/lint-tables.py` applies to the
     planning repo's copy; kept here so this repository can be checked on its own.)
  2. **an internal link that resolves to nothing** — `[x](../02-first-book.md)`
     after a rename, or `/guides/99-typo/`. Hugo does not resolve links written in
     markdown; a broken one is a 404 on the published site.

External `http(s)` links are not fetched: a CI job that needs the internet to answer
is a CI job that fails for reasons that are not the change.

**Image references are checked on request.** `--images` resolves every `<img>`, `<source>`
and `{{<img …>}}` src to a file and fails if it is missing or empty — Hugo passes a missing
image straight through and the reader gets a broken-image icon. It is opt-in because the
manual still carries ~40 such references in older sections (none in `advanced/bookstore/`),
and a check nobody can make green is a check people switch off.

**Known-broken links are baselined, not ignored.** This manual was imported with 100+
dead internal links, so a hard gate would be red on the day it landed and stay red
until someone fixed all of them — which means it would be disabled instead. The
baseline (`scripts/link-baseline.txt`, one `file:line: link` per line, no line
numbers) records what is already broken; the check fails only on a problem that is
**not** in it. Fixing a link means deleting its line; adding one is a deliberate
`--write-baseline`, visible in the diff.

Usage:
    scripts/check-docs.py                     # check, honouring the baseline
    scripts/check-docs.py --write-baseline    # record today's problems as accepted
    scripts/check-docs.py --strict            # ignore the baseline entirely

Exit: 0 clean, 1 at least one problem (each printed as `file:line: problem`).
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

DELIM = re.compile(r"^\|(\s*:?-{2,}:?\s*\|)+\s*$")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
# <img src=…>, <source src=…>, and the {{<img src="…">}} shortcode the pages use. Attributes
# are matched with or without quotes: `hugo --minify` emits them unquoted.
IMG = re.compile(r"(?:<img|<source|\{\{<\s*img)\b[^>]*?\bsrc\s*=\s*[\"\']?([^\"\'\s>]+)", re.I)
SKIP_SCHEMES = ("http://", "https://", "mailto:", "#", "tel:")


def cells(line: str) -> int:
    r"""Columns in one table row, counting **unescaped** pipes only.

    `\|` inside a cell is a literal pipe (goldmark keeps it), and a footer row like
    ``commands \| command <class.verb> \| classes`` is one cell, not four. Splitting
    naively reports a five-column row under a two-column delimiter — a false positive
    that would make the check untrustworthy.
    """
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    return len(re.split(r"(?<!\\)\|", body))


# ---------------------------------------------------------------------------
# 1. tables
# ---------------------------------------------------------------------------

def check_tables(path: pathlib.Path, lines: list[str], label: str | None = None) -> list[str]:
    problems: list[str] = []
    where = label or str(path)

    blocks, current, in_fence = [], [], False
    for number, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            # A directory tree or a box drawing inside a fence starts its lines with
            # `|` too; it is not a table and never was.
            in_fence = not in_fence
            if current:
                blocks.append(current)
                current = []
            continue
        if not in_fence and line.strip().startswith("|"):
            current.append((number, line))
        elif current:
            blocks.append(current)
            current = []
    if current:
        blocks.append(current)

    for block in blocks:
        first_number, first = block[0]
        # One `|`-prefixed line is prose with a pipe in it, not a table.
        if len(block) < 2:
            continue
        _, second = block[1]
        if not DELIM.match(second.strip()):
            # Only a block that *looks like* a table is a broken table: at least three
            # rows, at least two columns each, and a consistent width. Anything else is
            # a tree diagram or a stray pipe, and calling it a broken table is noise.
            widths = {cells(line) for _, line in block}
            if len(block) >= 3 and len(widths) == 1 and widths.pop() >= 2:
                problems.append(f"{where}:{first_number}: no delimiter row under the header "
                                f"(renders as text; the row is {second.strip()!r})")
            continue
        width = cells(second)
        for number, line in block[2:]:
            if cells(line) != width:
                problems.append(f"{where}:{number}: {cells(line)} column(s) under a "
                                f"{width}-column delimiter")
    return problems


# ---------------------------------------------------------------------------
# 2. internal links
# ---------------------------------------------------------------------------

def resolve(link: str, source: pathlib.Path, content: pathlib.Path) -> pathlib.Path | None:
    """Map a markdown link target to the file it should reach, or None if it is external."""
    if any(link.startswith(s) for s in SKIP_SCHEMES):
        return None

    target = link.split("#", 1)[0].split("?", 1)[0]
    if target == "":
        return None

    if target.startswith("/"):
        # Hugo serves content/<x>.md at /<x>/, so a root link is a content path.
        candidate = content / target.lstrip("/")
    else:
        candidate = source.parent / target

    candidate = pathlib.Path(str(candidate))
    # a directory link means the section index
    if candidate.suffix == "":
        for name in ("_index.md", "index.md"):
            if (candidate / name).is_file():
                return candidate / name
        return candidate
    return candidate


def check_links(path: pathlib.Path, lines: list[str], content: pathlib.Path,
                label: str | None = None) -> list[str]:
    problems: list[str] = []
    where = label or str(path)
    in_fence = False
    for number, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for link in LINK.findall(line):
            candidate = resolve(link, path, content)
            if candidate is None:
                continue
            if not candidate.exists():
                problems.append(f"{where}:{number}: link goes nowhere: {link}")
    return problems


def check_images(path: pathlib.Path, lines: list[str], content: pathlib.Path,
                 label: str | None = None) -> list[str]:
    """Every <img>/<source>/{{<img>}} src must be a file that exists (and is not empty).

    Hugo does not fail on a missing image: it copies the tag through to the page and the
    reader gets a broken-image icon. That is invisible to `hugo` and to the link check
    above, which only looks at markdown `[..](..)` links.
    """
    problems: list[str] = []
    where = label or str(path)
    in_fence = False
    for number, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for src in IMG.findall(line):
            if any(src.startswith(s) for s in SKIP_SCHEMES) or src.startswith("/"):
                continue
            candidate = pathlib.Path(str(path.parent / src.split("?", 1)[0].split("#", 1)[0]))
            if not candidate.is_file():
                problems.append(f"{where}:{number}: image goes nowhere: {src}")
            elif candidate.stat().st_size == 0:
                problems.append(f"{where}:{number}: image is empty: {src}")
    return problems


def main(argv: list[str]) -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(description="check the manual: tables, internal links and image references")
    ap.add_argument("--content", default=str(root / "content"))
    ap.add_argument("--baseline", default=str(root / "scripts" / "link-baseline.txt"))
    ap.add_argument("--write-baseline", action="store_true",
                    help="record the current problems as accepted")
    ap.add_argument("--strict", action="store_true", help="ignore the baseline")
    ap.add_argument("--images", action="store_true",
                    help="also check that every <img>/<source>/{{<img>}} src is a file that "
                         "exists; the manual has ~40 pre-existing ones elsewhere, so this is "
                         "opt-in until they are fixed")
    ap.add_argument("paths", nargs="*")
    args = ap.parse_args(argv)

    content = pathlib.Path(args.content)
    files = [pathlib.Path(p) for p in args.paths] or sorted(content.rglob("*.md"))
    if not files:
        print(f"no markdown under {content}", file=sys.stderr)
        return 1

    def label(path: pathlib.Path) -> str:
        """The path as a reader of the baseline sees it: relative to the repository.

        Absolute paths made the baseline useless the moment the tree was checked out
        somewhere else — a CI runner, a second clone — because no accepted key ever
        matched. A baseline is a statement about the file, not about this machine.
        """
        try:
            return path.resolve().relative_to(root).as_posix()
        except ValueError:
            return path.as_posix()

    problems: list[str] = []
    for path in files:
        lines = path.read_text(encoding="utf-8").split("\n")
        problems += check_tables(path, lines, label(path))
        found = check_links(path, lines, content, label(path))
        # A `.ja.md` page is a translation of a `.md` page, and it inherits that page's dead links:
        # the manual was imported with 100+ of them, and the baseline accepts them once. Reporting
        # the same target a second time from the translation would be noise that pushes people to
        # `--write-baseline` every time a page is translated. What a translation *can* do wrong is
        # invent a link the English page never had, so only those survive the filter.
        if path.name.endswith(".ja.md"):
            english = path.with_name(path.name[:-len(".ja.md")] + ".md")
            en_targets = set()
            if english.is_file():
                en_lines = english.read_text(encoding="utf-8").split("\n")
                en_targets = {t for line in en_lines for t in LINK.findall(line)}
            found = [p for p in found if p.rsplit(": ", 1)[-1] not in en_targets]
        problems += found
        if args.images:
            problems += check_images(path, lines, content, label(path))

    def key(problem: str) -> str:
        """`file:link` — the identity of a problem, without its line number, so an
        edit above it does not resurrect a baselined link."""
        where, _, rest = problem.partition(": ")
        path, _, _ = where.partition(":")
        return f"{path}: {rest}"

    if args.write_baseline:
        pathlib.Path(args.baseline).parent.mkdir(parents=True, exist_ok=True)
        # only links are baselined: a broken table is a formatting bug in the file that
        # has it and is worth fixing the moment it appears
        accepted = sorted({key(p) for p in problems if ": link goes nowhere:" in p})
        pathlib.Path(args.baseline).write_text(
            "# Links that were already broken when this check landed.\n"
            "# Fixing one means deleting its line here; adding one should be deliberate.\n"
            + "\n".join(accepted) + "\n", encoding="utf-8")
        print(f"wrote {args.baseline}: {len(accepted)} accepted link(s)")

    baseline = set()
    if not args.strict and pathlib.Path(args.baseline).is_file():
        for line in pathlib.Path(args.baseline).read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                baseline.add(line)

    unknown = [p for p in problems if key(p) not in baseline]
    accepted = len(problems) - len(unknown)

    for problem in unknown:
        print(problem)
    if unknown:
        print(f"fail  {len(unknown)} new problem(s) in {len(files)} file(s)"
              + (f" ({accepted} baselined)" if accepted else ""))
        return 1
    print(f"ok    {len(files)} file(s): tables and internal links"
          + (f" ({accepted} baselined)" if accepted else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

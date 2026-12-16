#!/usr/bin/env python3
"""Pair check for the manual's Japanese pages: missing, stale, or structurally off.

The manual is translated by filename — `page.ja.md` beside `page.md` — and the translator
(`kwik5-guides/translate/md.py`) records, in each translated page's front matter, the hash of the
English body it was made from. That means **this check needs no shared state and no model**: the
record travels with the page it describes.

    scripts/check-pairs.py                 # report; exit 1 on a missing/stale/broken pair
    scripts/check-pairs.py --strict        # also fail on pages still marked `translation: pending`
    scripts/check-pairs.py --coverage      # the per-section table, always exit 0

What is checked, and why each one is a real failure mode:

  * **missing** — an English page in a must-translate section with no `.ja.md`. Hugo renders nothing
    for a translation that does not exist, so the Japanese sidebar silently shrinks and the reader
    never learns there is an English original.
  * **stale** — the English body changed and the Japanese did not. This is *the* failure that had
    the pilot removed in 2026-11-26 ("a half-translated manual that lags every edit is worse than one
    language that is current"), so it is an error, not a warning.
  * **weight** — `ordersectionsby = 'weight'`; a translation that drops or changes the weight
    reorders the Japanese sidebar against the English one.
  * **headings** — a translated page whose heading count is off by more than one has lost or gained
    a section, which usually means a block was dropped by the segmenter.

Sections that stay English by policy (decisions.md D24: `dev/`, `oss/`, `Photoshop/`) are not
checked at all. Sections that may lag are checked only when a translation exists.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

MUST = ("ROOT", "introduction", "get_started", "essentials", "kwik_exporter", "kwik_editor",
        "tutorial")
MAY = ("kwik_CLI", "reference", "ai", "workflow", "advanced", "tools")
NEVER = ("dev", "oss", "Photoshop")

# keep identical to translate/md.py: a closing delimiter at end-of-file is valid
FM_RE = re.compile(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", re.S)
RE_HEADING = re.compile(r"^ {0,3}#{1,6}\s")
RE_FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


def headings(body: str) -> list[str]:
    """Real headings only: not inside a fence, not indented into a code block.

    `    #### Windows` is four spaces of code in the manual, not a heading — counting it as one made
    a faithful translation look like it had invented three sections.
    """
    out, in_fence = [], False
    for line in body.split("\n"):
        if RE_FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence or re.match(r"^(?: {4,}|\t)", line):
            continue
        if RE_HEADING.match(line):
            out.append(line)
    return out


def split_front_matter(text: str):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).split("\n"):
        kv = re.match(r"^([A-Za-z_][\w-]*)\s*:\s*(.*)$", line)
        if kv:
            v = kv.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            fm.setdefault(kv.group(1), v)
    return fm, text[m.end():]


def sha(s: str) -> str:
    """Must stay byte-identical to translate/md.py's sha(), or every page reads as stale."""
    return hashlib.sha256(s.encode()).hexdigest()[:16]


def section_of(rel: str) -> str:
    return rel.split(os.sep)[0] if os.sep in rel else "ROOT"


def english_pages():
    for dirpath, dirnames, filenames in os.walk(CONTENT):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for f in sorted(filenames):
            if f.endswith(".md") and not f.endswith(".ja.md"):
                yield os.path.join(dirpath, f)


def ja_path(path: str) -> str:
    stem, ext = os.path.splitext(path)
    return stem + ".ja" + ext


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true", help="also fail on `translation: pending`")
    ap.add_argument("--coverage", action="store_true", help="print the per-section table and exit 0")
    args = ap.parse_args()

    problems: list[str] = []
    counts: dict[str, dict[str, int]] = {}

    for path in english_pages():
        rel = os.path.relpath(path, CONTENT)
        sec = section_of(rel)
        c = counts.setdefault(sec, {"pages": 0, "translated": 0, "pending": 0, "stale": 0,
                                    "missing": 0})
        c["pages"] += 1
        if sec in NEVER:
            c["missing"] += 1
            continue
        raw = open(path, encoding="utf-8").read()
        if not raw.strip():
            # an empty page has nothing to translate; `content/introduction/structure.md` is one
            c["missing"] += 1
            continue
        en_fm, en_body = split_front_matter(raw)
        dst = ja_path(path)
        if not os.path.exists(dst):
            c["missing"] += 1
            if sec in MUST:
                problems.append(f"{rel}: no {os.path.basename(dst)} (must-translate section)")
            continue

        ja_fm, ja_body = split_front_matter(open(dst, encoding="utf-8").read())
        state = ja_fm.get("translation", "")
        if state == "pending":
            c["pending"] += 1
        else:
            c["translated"] += 1

        if en_fm.get("title") and not ja_fm.get("title", "").strip():
            # only pages that have a title in English need one in Japanese: sponsor.md is a legacy
            # page with no front matter at all
            problems.append(f"{rel}: translation has no title")
        if en_fm.get("weight") != ja_fm.get("weight"):
            problems.append(f"{rel}: weight {ja_fm.get('weight')!r} != English {en_fm.get('weight')!r}")

        recorded = ja_fm.get("source_hash", "")
        if state != "pending":
            if not recorded:
                problems.append(f"{rel}: no source_hash — cannot tell whether it is stale")
            elif recorded != sha(en_body):
                c["stale"] += 1
                problems.append(f"{rel}: stale (English body changed since {ja_fm.get('translated_at', '?')})")

        n_en = len(headings(en_body))
        n_ja = len(headings(ja_body))
        if abs(n_en - n_ja) > 1:
            problems.append(f"{rel}: {n_ja} heading(s) vs {n_en} in English")

    if args.coverage:
        print(f"{'section':16} {'pages':>5} {'done':>5} {'pending':>7} {'stale':>5} {'none':>5}")
        for sec in sorted(counts):
            c = counts[sec]
            note = " (English by policy)" if sec in NEVER else ""
            print(f"{sec:16} {c['pages']:5d} {c['translated']:5d} {c['pending']:7d} "
                  f"{c['stale']:5d} {c['missing']:5d}{note}")
        return 0

    pending = sum(c["pending"] for c in counts.values())
    for p in problems:
        print("FAIL", p)
    if args.strict and pending:
        print(f"FAIL {pending} page(s) still `translation: pending`")
    print(f"\n{'ok' if not problems and not (args.strict and pending) else 'not ok'} — "
          f"{sum(c['translated'] for c in counts.values())} translated, {pending} pending, "
          f"{sum(c['stale'] for c in counts.values())} stale, "
          f"{sum(c['missing'] for c in counts.values())} English-only")
    return 1 if problems or (args.strict and pending) else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Lint paper notes against the word limits in CLAUDE.md / the read-paper skill.

Limits: summary ≤25 words, "Key insights" ≤100, "Implementation & results" ≤100.

A "word" = a whitespace-separated token containing a letter or digit, after stripping
markdown links ([label](url) → label), [[wiki-links]], HTML comments, and `*_\\`` markers.
This is close to a human count but will differ slightly on math/symbols — it's a guardrail,
not a courtroom.

    uv run tools/check_notes.py                 # check every note in papers/
    uv run tools/check_notes.py papers/x.md ... # check only the given notes

Exits non-zero if any note is over a limit (usable as a commit/CI gate).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PAPERS_DIR = ROOT / "papers"
LIMITS = {"summary": 25, "Key insights": 100, "Implementation & results": 100}

_FM = re.compile(r"\A---\n(.*?)\n---\n?(.*)\Z", re.DOTALL)


def count_words(text: str) -> int:
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.DOTALL)        # html comments
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)            # [label](url) -> label
    text = re.sub(r"\[\[([^\]]*)\]\]", r"\1", text)                 # [[wiki]] -> wiki
    text = re.sub(r"[`*_]", "", text)                               # emphasis/code markers
    return sum(1 for tok in text.split() if re.search(r"[A-Za-z0-9]", tok))


def section_body(body: str, name: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(name)}\s*\n(.*?)(?=^##\s|\Z)", body,
                  flags=re.DOTALL | re.MULTILINE)
    return m.group(1) if m else None


def check_note(path: Path) -> list[str]:
    m = _FM.match(path.read_text(encoding="utf-8"))
    if not m:
        return []
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as exc:
        return [f"frontmatter YAML error: {exc}"]
    if not isinstance(fm, dict) or not fm.get("title"):
        return []  # not a paper note
    body = m.group(2)

    issues: list[str] = []
    summary = fm.get("summary")
    if not summary:
        issues.append("summary: MISSING (≤25 words expected)")
    else:
        n = count_words(str(summary))
        if n > LIMITS["summary"]:
            issues.append(f"summary: {n} words > {LIMITS['summary']}")
    for sec in ("Key insights", "Implementation & results"):
        seg = section_body(body, sec)
        if seg is not None:
            n = count_words(seg)
            if n > LIMITS[sec]:
                issues.append(f"{sec}: {n} words > {LIMITS[sec]}")
    return issues


def main(argv: list[str]) -> int:
    if argv:
        paths = [Path(a) if Path(a).is_absolute() else ROOT / a for a in argv]
    else:
        paths = sorted(p for p in PAPERS_DIR.glob("*.md") if p.name != "README.md")

    total_issues = 0
    for path in paths:
        issues = check_note(path)
        if issues:
            total_issues += len(issues)
            print(f"✗ {path.relative_to(ROOT)}")
            for i in issues:
                print(f"    {i}")

    n = len(paths)
    if total_issues:
        print(f"\n{total_issues} issue(s) across {n} note(s) — trim to fit the limits.")
        return 1
    print(f"✓ all {n} note(s) within word limits ({', '.join(f'{k} ≤{v}' for k, v in LIMITS.items())}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

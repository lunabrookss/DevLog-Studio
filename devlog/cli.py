from __future__ import annotations

import argparse
from pathlib import Path

from .parser import extract_entries
from .summarize import (
    summarize_timeline,
    summarize_tags,
    write_markdown_timeline,
    write_markdown_tags,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="devlog")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(sp: argparse.ArgumentParser):
        sp.add_argument("paths", nargs="+", help="paths to notes (files/dirs)")
        sp.add_argument("--out", default="out", help="output directory")

    scan = sub.add_parser("scan", help="scan notes and write summaries")
    common(scan)

    timeline = sub.add_parser("timeline", help="write only the timeline")
    common(timeline)

    tags = sub.add_parser("tags", help="write only tag counts")
    common(tags)

    ns = ap.parse_args(argv)
    paths = [Path(p) for p in ns.paths]
    outdir = Path(ns.out)
    outdir.mkdir(parents=True, exist_ok=True)

    entries = extract_entries(paths)

    if ns.cmd in {"scan", "timeline"}:
        items = summarize_timeline(entries)
        write_markdown_timeline(items, outdir / "timeline.md")

    if ns.cmd in {"scan", "tags"}:
        items = summarize_tags(entries)
        write_markdown_tags(items, outdir / "tags.md")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())


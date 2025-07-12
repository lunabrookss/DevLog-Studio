from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Dict


@dataclass
class Entry:
    date: str
    title: str
    tags: List[str]
    body: str
    path: str


DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})(?:\s+[-–—]\s+)?(.*)$")
TAGS_RE = re.compile(r"(?:^|\s)#([a-zA-Z0-9_\-]+)")


def parse_note(text: str, path: str = "") -> List[Entry]:
    lines = [l.rstrip("\n") for l in text.splitlines()]
    title = lines[0].lstrip("# ") if lines else ""
    tags = sorted(set(TAGS_RE.findall(text)))

    date = ""
    m = DATE_RE.match(title)
    if m:
        date, maybe = m.groups()
        title = maybe.strip() or title

    body = "\n".join(lines[1:]).strip()
    if not date:
        # Fallback: search first date-like line
        for l in lines:
            mm = DATE_RE.match(l)
            if mm:
                date = mm.group(1)
                break

    return [Entry(date=date, title=title, tags=tags, body=body, path=path)]


def extract_entries(paths: Iterable[Path]) -> List[Entry]:
    entries: List[Entry] = []
    for p in paths:
        if p.is_dir():
            entries.extend(extract_entries(p.glob("**/*.md")))
        elif p.is_file() and p.suffix.lower() == ".md":
            try:
                entries.extend(parse_note(p.read_text(encoding="utf-8"), str(p)))
            except Exception:
                # Be tolerant to broken notes
                continue
    return entries

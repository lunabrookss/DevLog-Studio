from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import List, Dict

from .parser import Entry


def summarize_timeline(entries: List[Entry]) -> List[Dict[str, str]]:
    items = [
        {"date": e.date, "title": e.title, "path": e.path}
        for e in entries
    ]
    items.sort(key=lambda x: (x.get("date") or "9999-99-99", x.get("title") or ""))
    return items


def summarize_tags(entries: List[Entry]) -> List[Dict[str, str]]:
    c = Counter(tag for e in entries for tag in e.tags)
    return [
        {"tag": k, "count": str(v)}
        for k, v in sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))
    ]


def write_markdown_timeline(items: List[Dict[str, str]], out: Path) -> None:
    lines = ["# Timeline"]
    for it in items:
        date = it.get("date") or "(unknown date)"
        title = it.get("title") or "(untitled)"
        path = it.get("path") or ""
        lines.append(f"- {date} — {title}  ({path})")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_markdown_tags(items: List[Dict[str, str]], out: Path) -> None:
    lines = ["# Tags"]
    for it in items:
        lines.append(f"- #{it['tag']}: {it['count']}")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


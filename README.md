# DevLog Studio

A small solo project to track and summarize development logs across personal projects. The idea is to drop Markdown notes into a `logs/` folder and let a tiny CLI generate summaries, timelines, and tag overviews without any heavy dependencies.

## Why

I often keep scattered notes about bugs, ideas, and mini-milestones. This tool offers a simple, offline way to consolidate them.

## Goals

- Parse Markdown notes with lightweight rules
- Extract dates, tags, and titles
- Generate timeline and tag summaries into `out/`
- Keep it simple: standard library only

## Usage

```bash
python3 -m devlog.cli scan logs/ --out out/
python3 -m devlog.cli timeline logs/ --out out/
```

## Project layout

```
devlog/
  __init__.py
  parser.py
  summarize.py
  cli.py
logs/
out/
```


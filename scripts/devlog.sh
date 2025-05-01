#!/usr/bin/env bash
set -euo pipefail

OUT=${1:-out}
python3 -m devlog.cli scan logs/ --out "$OUT"


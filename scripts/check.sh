#!/bin/bash
# The checks a change must pass before a PR. The cloud Stop hook
# (.claude/hooks/on-stop.sh) and CI (.github/workflows/check.yml) both run this.
# Standard library only, so a fresh clone needs no install.
cd "$(dirname "$0")/.." || exit 1

failed=""
python3 scripts/check.py || failed="$failed site"

if [ -n "$failed" ]; then echo "FAILED:$failed"; exit 1; fi
echo "All checks passed"

#!/usr/bin/env bash
set -euo pipefail

REPO_URL=${1:-https://github.com/your-github-handle/searchmarket.git}
WORKDIR=${2:-searchmarket}
PYTHON=${PYTHON:-python3}

if [ ! -d "$WORKDIR" ]; then
  git clone "$REPO_URL" "$WORKDIR"
fi

cd "$WORKDIR"
if [ ! -d .venv ]; then
  $PYTHON -m venv .venv
fi
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

coverage run -m pytest
coverage html

if [ -f logs/searchmarket.log ]; then
  $PYTHON scripts/validate_logs.py logs/searchmarket.log
fi

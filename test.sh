#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -m venv "$tmp/sdk"
"$tmp/sdk/bin/pip" install --only-binary=:all: --require-hashes -r requirements.txt
"$tmp/sdk/bin/python" smoke.py

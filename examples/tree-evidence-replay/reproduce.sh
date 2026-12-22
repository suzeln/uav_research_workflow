#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -m unittest -v
python3 replay.py

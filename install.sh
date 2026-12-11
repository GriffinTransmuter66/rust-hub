#!/bin/sh
set -eu
python -m venv .venv
. .venv/bin/activate
pip install -e .
echo installed rust-hub
# 2gxv-75f2

#!/bin/bash

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
VENV_DIR="$SCRIPT_DIR/.venv"

if [ ! -d "$VENV_DIR" ]; then
  python3 -m venv "$VENV_DIR"
  echo "Virtual environment created at $VENV_DIR"
else
  echo ".venv already exists at $VENV_DIR"
fi

source "$VENV_DIR/bin/activate"
pip install -r "$SCRIPT_DIR/requirements.txt"
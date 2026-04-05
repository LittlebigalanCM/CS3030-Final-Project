#!/usr/bin/env bash
# setup.sh orchestrates environment creation, dependency installation, and launches the automation script.
set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
fi

source venv/Scripts/activate
pip install -r requirements.txt

if [ ! -d "output" ]; then
    echo "Creating output directory..."
    mkdir output
fi

echo "Running automation script..."
python src/automation.py
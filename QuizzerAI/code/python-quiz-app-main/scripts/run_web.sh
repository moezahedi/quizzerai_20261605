#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONPATH="${PWD}"
export QUIZZER_HOST="${QUIZZER_HOST:-0.0.0.0}"
export QUIZZER_PORT="${QUIZZER_PORT:-8080}"
python src/main.py

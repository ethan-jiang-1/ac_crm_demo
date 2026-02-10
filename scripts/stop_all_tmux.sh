#!/bin/bash
# Stop persistent services (tmux)
# Location: scripts/stop_all_tmux.sh
# Purpose: Stop services and kill the tmux session.
set -e

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SESSION_NAME="crm-services"

cd "$ROOT_DIR"

./scripts/stop_all.sh || true

if command -v tmux >/dev/null 2>&1; then
  if tmux has-session -t "$SESSION_NAME" 2>/dev/null; then
    tmux kill-session -t "$SESSION_NAME"
    echo "tmux session '$SESSION_NAME' stopped"
  else
    echo "tmux session '$SESSION_NAME' not found"
  fi
else
  echo "tmux is not installed"
fi

#!/bin/bash
# Persistent start (tmux)
# Location: scripts/start_all_tmux.sh
# Purpose: Start services in a tmux session so they keep running after terminal closes.
set -e

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SESSION_NAME="crm-services"

cd "$ROOT_DIR"

if ! command -v tmux >/dev/null 2>&1; then
  echo "tmux is not installed. Please install tmux or use ./scripts/start_all.sh --dev"
  exit 1
fi

MODE_ARGS=("$@")
if [ ${#MODE_ARGS[@]} -eq 0 ]; then
  MODE_ARGS=("--dev")
fi

if tmux has-session -t "$SESSION_NAME" 2>/dev/null; then
  echo "tmux session '$SESSION_NAME' already exists. Killing it..."
  tmux kill-session -t "$SESSION_NAME"
fi

CMD="./scripts/start_all.sh ${MODE_ARGS[*]}"

tmux new-session -d -s "$SESSION_NAME" "$CMD"

echo "CRM services started in tmux session: $SESSION_NAME"
echo "Attach: tmux attach -t $SESSION_NAME"
echo "Stop: ./scripts/stop_all_tmux.sh"

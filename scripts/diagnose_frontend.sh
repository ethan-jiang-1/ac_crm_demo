#!/bin/bash
# Frontend/Backend diagnostics bundle
# Location: scripts/diagnose_frontend.sh
# Purpose: Capture ports, health, logs, and tmux status into logs/diagnostics_frontend_*.txt
set -e

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
LOG_DIR="$ROOT_DIR/logs"
TS="$(date +"%Y%m%d_%H%M%S")"
OUT_FILE="$LOG_DIR/diagnostics_frontend_${TS}.txt"

mkdir -p "$LOG_DIR"

{
  echo "=== CRM Diagnostics (Frontend) ==="
  echo "Timestamp: $(date)"
  echo "Root: ${ROOT_DIR}"
  echo ""

  echo "-- System --"
  uname -a || true
  echo "Shell: $SHELL"
  echo "Node: $(node -v 2>/dev/null || echo 'missing')"
  echo "NPM: $(npm -v 2>/dev/null || echo 'missing')"
  echo ""

  echo "-- PIDs --"
  if [ -f "$ROOT_DIR/.pids" ]; then
    cat "$ROOT_DIR/.pids"
  else
    echo ".pids not found"
  fi
  echo ""

  echo "-- Listening Ports (3000-3002, 8000-8002) --"
  lsof -nP -iTCP:3000-3002 -sTCP:LISTEN || true
  lsof -nP -iTCP:8000-8002 -sTCP:LISTEN || true
  echo ""

  echo "-- Processes (vite/uvicorn) --"
  pgrep -fl "vite|uvicorn|node.*vite" || true
  echo ""

  echo "-- Curl Health --"
  for host in localhost 127.0.0.1; do
    for port in 3000 3001; do
      code=$(curl -s -o /dev/null -w "%{http_code}" "http://${host}:${port}/" || true)
      echo "GET http://${host}:${port}/ => ${code}"
    done
  done
  for host in localhost 127.0.0.1; do
    for port in 8000 8001; do
      code=$(curl -s -o /dev/null -w "%{http_code}" "http://${host}:${port}/health" || true)
      echo "GET http://${host}:${port}/health => ${code}"
    done
  done
  echo ""

  echo "-- Network Interfaces (summary) --"
  ifconfig | awk '/^[a-z0-9]+: /{iface=$1} /inet /{print iface, $2}' | sed 's/://'
  echo ""

  echo "-- tmux Sessions --"
  if command -v tmux >/dev/null 2>&1; then
    tmux ls 2>/dev/null || echo "no tmux sessions"
  else
    echo "tmux not installed"
  fi
  echo ""

  echo "-- frontend/.env --"
  if [ -f "$ROOT_DIR/frontend/.env" ]; then
    cat "$ROOT_DIR/frontend/.env"
  else
    echo "frontend/.env not found"
  fi
  echo ""

  echo "-- frontend_console.log (tail) --"
  tail -n 80 "$LOG_DIR/frontend_console.log" 2>/dev/null || echo "frontend_console.log not found"
  echo ""

  echo "-- backend_console.log (tail) --"
  tail -n 80 "$LOG_DIR/backend_console.log" 2>/dev/null || echo "backend_console.log not found"
  echo ""

  echo "-- Curl Health (LAN IP if available) --"
  LAN_IP=""
  if command -v ipconfig >/dev/null 2>&1; then
    LAN_IP=$(ipconfig getifaddr en0 2>/dev/null || true)
  fi
  if [ -z "$LAN_IP" ]; then
    LAN_IP=$(ifconfig | awk '/inet / && $2 != "127.0.0.1"{print $2; exit}' || true)
  fi
  if [ -n "$LAN_IP" ]; then
    for port in 3000 3001; do
      code=$(curl -s -o /dev/null -w "%{http_code}" "http://${LAN_IP}:${port}/" || true)
      echo "GET http://${LAN_IP}:${port}/ => ${code}"
    done
    for port in 8000 8001; do
      code=$(curl -s -o /dev/null -w "%{http_code}" "http://${LAN_IP}:${port}/health" || true)
      echo "GET http://${LAN_IP}:${port}/health => ${code}"
    done
  else
    echo "LAN IP not detected"
  fi
  echo ""
} > "$OUT_FILE"

echo "Diagnostics written to: $OUT_FILE"

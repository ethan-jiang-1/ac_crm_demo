# Scripts Overview

This folder contains operational scripts for starting, stopping, and diagnosing the CRM system.

## Core startup/stop
- `start_all.sh`: Start backend + frontend (supports `--dev` and `--detach`). Writes logs under `logs/` and PIDs to `.pids`.
- `stop_all.sh`: Stop backend + frontend using `.pids` and process fallbacks.
- `start_dev.sh`: Shortcut for `start_all.sh --dev`.

## Persistent (tmux) mode
- `start_all_tmux.sh`: Run `start_all.sh` inside a tmux session for long-running services.
- `stop_all_tmux.sh`: Stop services and kill the tmux session.

## Diagnostics
- `diagnose_frontend.sh`: Collect quick diagnostics (ports, curl health, logs, tmux status) into `logs/diagnostics_frontend_*.txt`.

## Common usage
- Dev start (foreground): `./scripts/start_all.sh --dev`
- Dev start (background): `./scripts/start_all.sh --dev --detach`
- Persistent start (tmux): `./scripts/start_all_tmux.sh`
- Stop: `./scripts/stop_all.sh`
- Stop tmux: `./scripts/stop_all_tmux.sh`
- Diagnose: `./scripts/diagnose_frontend.sh`

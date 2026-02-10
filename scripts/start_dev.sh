#!/bin/bash
# Dev shortcut
# Location: scripts/start_dev.sh
# Purpose: Run start_all.sh in dev mode (auth disabled).
exec "$(dirname "$0")/start_all.sh" --dev "$@"

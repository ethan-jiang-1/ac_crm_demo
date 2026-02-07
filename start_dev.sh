#!/bin/bash
# Shortcut for: ./start_all.sh --dev
# Starts both servers with auth disabled
exec "$(dirname "$0")/start_all.sh" --dev "$@"

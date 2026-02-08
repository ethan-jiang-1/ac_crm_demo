# Project Launcher Skill

A unified entry point for full-stack projects (Python backend + React frontend).

## Problem Statement

Full-stack projects often suffer from:
- Multiple startup scripts (`start.sh`, `dev.sh`, `run.py`, etc.)
- Port conflicts and random port assignment
- Orphaned processes after stopping
- Unclear startup status
- Difficult troubleshooting

## Solution

A single `project.sh` entry point with consistent subcommands:

```bash
./project.sh start     # Start all services
./project.sh stop      # Stop all services  
./project.sh status    # Check service status
./project.sh logs      # View aggregated logs
./project.sh doctor    # Run diagnostics
```

## Installation

1. Copy `templates/project.sh` to your project root
2. Customize the `CONFIG` section
3. Make it executable: `chmod +x project.sh`

## Template

```bash
#!/bin/bash
# project.sh - Unified project launcher

set -e

# ==================== CONFIG ====================
PROJECT_NAME="MyProject"
BACKEND_CMD="python -m uvicorn app.main:app --reload --port 8000"
FRONTEND_CMD="npm run dev -- --port 3000"
BACKEND_PORT=8000
FRONTEND_PORT=3000
LOGS_DIR="./logs"
PIDS_FILE="./.pids"
# ================================================

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Commands
start() {
    echo -e "${GREEN}Starting $PROJECT_NAME...${NC}"
    
    # Check ports
    if lsof -i :$BACKEND_PORT >/dev/null 2>&1; then
        echo -e "${RED}Port $BACKEND_PORT is in use${NC}"
        echo "Run: ./project.sh stop"
        exit 1
    fi
    
    # Start services
    mkdir -p $LOGS_DIR
    
    cd backend && eval "$BACKEND_CMD > ../$LOGS_DIR/backend.log 2>&1 &"
    echo $! > ../$PIDS_FILE
    cd ..
    
    cd frontend && eval "$FRONTEND_CMD > ../$LOGS_DIR/frontend.log 2>&1 &"
    echo $! >> $PIDS_FILE
    cd ..
    
    echo -e "${GREEN}Started!${NC}"
    echo "  Backend:  http://localhost:$BACKEND_PORT"
    echo "  Frontend: http://localhost:$FRONTEND_PORT"
}

stop() {
    echo -e "${YELLOW}Stopping $PROJECT_NAME...${NC}"
    
    if [ -f $PIDS_FILE ]; then
        while read pid; do
            kill $pid 2>/dev/null || true
        done < $PIDS_FILE
        rm -f $PIDS_FILE
    fi
    
    # Fallback: kill by port
    lsof -t -i :$BACKEND_PORT | xargs kill -9 2>/dev/null || true
    lsof -t -i :$FRONTEND_PORT | xargs kill -9 2>/dev/null || true
    
    echo -e "${GREEN}Stopped${NC}"
}

status() {
    echo "Service Status:"
    
    if lsof -i :$BACKEND_PORT >/dev/null 2>&1; then
        echo -e "  Backend (:$BACKEND_PORT): ${GREEN}Running${NC}"
    else
        echo -e "  Backend (:$BACKEND_PORT): ${RED}Stopped${NC}"
    fi
    
    if lsof -i :$FRONTEND_PORT >/dev/null 2>&1; then
        echo -e "  Frontend (:$FRONTEND_PORT): ${GREEN}Running${NC}"
    else
        echo -e "  Frontend (:$FRONTEND_PORT): ${RED}Stopped${NC}"
    fi
}

logs() {
    service=${1:-all}
    
    case $service in
        backend)
            tail -f $LOGS_DIR/backend.log
            ;;
        frontend)
            tail -f $LOGS_DIR/frontend.log
            ;;
        *)
            echo "Viewing all logs..."
            tail -f $LOGS_DIR/*.log
            ;;
    esac
}

doctor() {
    echo "Running diagnostics..."
    
    # Check ports
    echo "Ports:"
    for port in $BACKEND_PORT $FRONTEND_PORT; do
        if lsof -i :$port >/dev/null 2>&1; then
            echo "  :$port - ${YELLOW}In Use${NC}"
        else
            echo "  :$port - ${GREEN}Free${NC}"
        fi
    done
    
    # Check dependencies
    echo "Dependencies:"
    command -v python >/dev/null && echo "  Python: OK" || echo "  Python: ${RED}Missing${NC}"
    command -v node >/dev/null && echo "  Node: OK" || echo "  Node: ${RED}Missing${NC}"
}

# Main
case ${1:-help} in
    start) start ;;
    stop) stop ;;
    status) status ;;
    logs) logs $2 ;;
    doctor) doctor ;;
    *)
        echo "Usage: ./project.sh {start|stop|status|logs|doctor}"
        echo ""
        echo "Commands:"
        echo "  start    - Start all services"
        echo "  stop     - Stop all services"
        echo "  status   - Check service status"
        echo "  logs     - View logs (backend|frontend|all)"
        echo "  doctor   - Run diagnostics"
        ;;
esac
```

## Best Practices

1. **Fixed Ports**: Use fixed ports and fail fast if occupied
2. **PID Tracking**: Track PIDs for reliable stopping
3. **Port Fallback**: If PID file lost, fallback to port-based killing
4. **Status Visibility**: Always show current status clearly
5. **One Entry**: Only one script to remember

## Examples

See `examples/` directory for real-world implementations.

## Troubleshooting

**Port already in use**: Run `./project.sh stop` first
**Process not stopping**: Use `lsof -i :PORT` to find PID and `kill -9 PID`
**Logs not showing**: Check `$LOGS_DIR` exists and is writable

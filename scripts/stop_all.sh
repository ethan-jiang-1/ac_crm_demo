#!/bin/bash
# CRM System Stop Script
# Location: scripts/stop_all.sh
# Purpose: Stop backend + frontend using .pids and fallback process matching.

cd "$(dirname "$0")/.."
PROJECT_ROOT=$(pwd)
PIDS_FILE="$PROJECT_ROOT/.pids"

GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m'

# 优雅停止进程：先 SIGTERM，等 3 秒，再 SIGKILL
graceful_kill() {
    local pid=$1
    local name=$2
    if kill -0 $pid 2>/dev/null; then
        kill $pid 2>/dev/null
        # 等待进程退出
        for i in $(seq 1 30); do
            if ! kill -0 $pid 2>/dev/null; then
                echo -e "  ${GREEN}$name stopped (PID $pid)${NC}"
                return 0
            fi
            sleep 0.1
        done
        # 还没退出，强制杀
        kill -9 $pid 2>/dev/null
        echo -e "  ${GREEN}$name force-killed (PID $pid)${NC}"
    fi
}

echo "========================================"
echo "CRM System Stop"
echo "========================================"
echo ""

STOPPED_SOMETHING=false

# --- 1. 从 .pids 文件精确停止 ---
if [ -f "$PIDS_FILE" ]; then
    echo "Reading .pids file..."
    source "$PIDS_FILE"

    if [ -n "$BACKEND_PID" ]; then
        if kill -0 $BACKEND_PID 2>/dev/null; then
            echo "Stopping Backend (PID $BACKEND_PID, port $BACKEND_PORT)..."
            graceful_kill $BACKEND_PID "Backend"
            STOPPED_SOMETHING=true
        else
            echo "  Backend (PID $BACKEND_PID): already stopped"
        fi
    fi

    if [ -n "$FRONTEND_PID" ]; then
        if kill -0 $FRONTEND_PID 2>/dev/null; then
            echo "Stopping Frontend (PID $FRONTEND_PID, port $FRONTEND_PORT)..."
            graceful_kill $FRONTEND_PID "Frontend"
            STOPPED_SOMETHING=true
        else
            echo "  Frontend (PID $FRONTEND_PID): already stopped"
        fi
    fi

    rm -f "$PIDS_FILE"
    echo ""
fi

# --- 2. 兜底：按进程名匹配清理残留 ---
echo "Cleaning up remaining processes..."

# uvicorn (backend)
UVICORN_PIDS=$(pgrep -f "uvicorn app.main:app" 2>/dev/null || true)
if [ -n "$UVICORN_PIDS" ]; then
    echo "$UVICORN_PIDS" | while read pid; do
        graceful_kill $pid "uvicorn ($pid)"
        STOPPED_SOMETHING=true
    done
fi

# vite/node (frontend)
VITE_PIDS=$(pgrep -f "node.*vite" 2>/dev/null || true)
if [ -n "$VITE_PIDS" ]; then
    echo "$VITE_PIDS" | while read pid; do
        graceful_kill $pid "vite ($pid)"
        STOPPED_SOMETHING=true
    done
fi

# --- 3. 扫描端口范围确认干净 ---
echo ""
echo "========================================"
echo "Final Status"
echo "========================================"

ALL_CLEAN=true

# 检查后端端口范围
for port in $(seq 8000 8100); do
    if lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1; then
        PID=$(lsof -Pi :$port -sTCP:LISTEN -t 2>/dev/null | head -1)
        CMD=$(ps -p $PID -o comm= 2>/dev/null || echo "unknown")
        if echo "$CMD" | grep -qiE "python|uvicorn"; then
            echo -e "${RED}Port $port still in use by $CMD (PID $PID) — killing${NC}"
            graceful_kill $PID "$CMD"
        fi
    fi
done

# 检查前端端口范围
for port in $(seq 3000 3100); do
    if lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1; then
        PID=$(lsof -Pi :$port -sTCP:LISTEN -t 2>/dev/null | head -1)
        CMD=$(ps -p $PID -o comm= 2>/dev/null || echo "unknown")
        if echo "$CMD" | grep -qiE "node|vite"; then
            echo -e "${RED}Port $port still in use by $CMD (PID $PID) — killing${NC}"
            graceful_kill $PID "$CMD"
        fi
    fi
done

# 最终确认
sleep 1
REMAINING=false
for port in $(seq 8000 8100); do
    if lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1; then
        PID=$(lsof -Pi :$port -sTCP:LISTEN -t 2>/dev/null | head -1)
        CMD=$(ps -p $PID -o comm= 2>/dev/null || echo "unknown")
        if echo "$CMD" | grep -qiE "python|uvicorn|node|vite"; then
            echo -e "${RED}Port $port: still occupied by $CMD (PID $PID)${NC}"
            REMAINING=true
        fi
    fi
done
for port in $(seq 3000 3100); do
    if lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1; then
        PID=$(lsof -Pi :$port -sTCP:LISTEN -t 2>/dev/null | head -1)
        CMD=$(ps -p $PID -o comm= 2>/dev/null || echo "unknown")
        if echo "$CMD" | grep -qiE "python|uvicorn|node|vite"; then
            echo -e "${RED}Port $port: still occupied by $CMD (PID $PID)${NC}"
            REMAINING=true
        fi
    fi
done

echo ""
if [ "$REMAINING" = false ]; then
    echo -e "${GREEN}All CRM services stopped.${NC}"
    exit 0
else
    echo -e "${RED}Some processes could not be stopped. Try: kill -9 <PID>${NC}"
    exit 1
fi

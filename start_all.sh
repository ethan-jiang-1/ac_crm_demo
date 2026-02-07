#!/bin/bash
# CRM System Startup Script
#
# Usage:
#   ./start_all.sh          - 正常启动（需要登录）
#   ./start_all.sh --dev    - 开发模式（跳过认证）

set -e

cd "$(dirname "$0")"
PROJECT_ROOT=$(pwd)
LOGS_DIR="$PROJECT_ROOT/logs"
PIDS_FILE="$PROJECT_ROOT/.pids"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# 解析参数
DEV_MODE=false
if [ "$1" = "--dev" ] || [ "$1" = "-d" ]; then
    DEV_MODE=true
fi

# 查找空闲端口
find_free_port() {
    local start=$1
    local end=$2
    for port in $(seq $start $end); do
        if ! lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1; then
            echo $port
            return 0
        fi
    done
    return 1
}

# 清理函数
cleanup() {
    echo ""
    echo "Shutting down services..."
    if [ -n "$BACKEND_PID" ] && kill -0 $BACKEND_PID 2>/dev/null; then
        kill $BACKEND_PID 2>/dev/null
        echo "  - Backend stopped (PID $BACKEND_PID)"
    fi
    if [ -n "$FRONTEND_PID" ] && kill -0 $FRONTEND_PID 2>/dev/null; then
        kill $FRONTEND_PID 2>/dev/null
        echo "  - Frontend stopped (PID $FRONTEND_PID)"
    fi
    rm -f "$PIDS_FILE"
    echo "========================================"
    exit 0
}

trap cleanup INT TERM

mkdir -p "$LOGS_DIR"

echo "========================================"
echo "CRM System Startup"
echo "========================================"

if [ "$DEV_MODE" = true ]; then
    echo -e "${YELLOW}  Mode: DEVELOPMENT (Auth Disabled)${NC}"
else
    echo "  Mode: Normal (Auth Required)"
fi
echo ""

# --- Backend ---
echo "Finding available backend port (8000-8100)..."
BACKEND_PORT=$(find_free_port 8000 8100)
if [ -z "$BACKEND_PORT" ]; then
    echo -e "${RED}No free ports in range 8000-8100${NC}"
    exit 1
fi

echo "Starting Backend on port $BACKEND_PORT..."
cd "$PROJECT_ROOT/backend"
source venv/bin/activate

if [ "$DEV_MODE" = true ]; then
    export SKIP_AUTH=true
    export ENV=dev
else
    export SKIP_AUTH=false
fi

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port $BACKEND_PORT --log-level info \
    > "$LOGS_DIR/backend_console.log" 2>&1 &
BACKEND_PID=$!

echo -e "  ${GREEN}Backend PID: $BACKEND_PID, Port: $BACKEND_PORT${NC}"
if [ "$DEV_MODE" = true ]; then
    echo -e "  ${YELLOW}Auth: DISABLED (SKIP_AUTH=true)${NC}"
fi

# 等待后端启动
sleep 2
if ! kill -0 $BACKEND_PID 2>/dev/null; then
    echo -e "${RED}Backend failed to start. Check $LOGS_DIR/backend_console.log${NC}"
    exit 1
fi
echo ""

# --- Frontend ---
echo "Finding available frontend port (3000-3100)..."
FRONTEND_PORT=$(find_free_port 3000 3100)
if [ -z "$FRONTEND_PORT" ]; then
    echo -e "${RED}No free ports in range 3000-3100${NC}"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

echo "Starting Frontend on port $FRONTEND_PORT..."
cd "$PROJECT_ROOT/frontend"
export BACKEND_PORT=$BACKEND_PORT
npm run dev -- --port $FRONTEND_PORT > "$LOGS_DIR/frontend_console.log" 2>&1 &
FRONTEND_PID=$!

echo -e "  ${GREEN}Frontend PID: $FRONTEND_PID, Port: $FRONTEND_PORT${NC}"
echo -e "  ${GREEN}Proxy /api -> http://localhost:$BACKEND_PORT${NC}"

# 写入 PID 文件
cat > "$PIDS_FILE" <<EOF
BACKEND_PID=$BACKEND_PID
BACKEND_PORT=$BACKEND_PORT
FRONTEND_PID=$FRONTEND_PID
FRONTEND_PORT=$FRONTEND_PORT
EOF

echo ""
echo "========================================"
echo -e "${GREEN}All services started!${NC}"
echo ""
echo "  Backend API:  http://localhost:$BACKEND_PORT/docs"
echo "  Frontend:     http://localhost:$FRONTEND_PORT"
echo ""
if [ "$DEV_MODE" = true ]; then
    echo -e "  ${GREEN}Quick access: http://localhost:$FRONTEND_PORT/customers${NC}"
    echo "  (No login required)"
else
    echo "  Login: http://localhost:$FRONTEND_PORT/login"
fi
echo ""
echo "  Logs: $LOGS_DIR/"
echo "  Stop: ./stop_all.sh or Ctrl+C"
echo "========================================"

# 等待进程
wait $BACKEND_PID $FRONTEND_PID

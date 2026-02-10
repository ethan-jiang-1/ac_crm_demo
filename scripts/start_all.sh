#!/bin/bash
# CRM System Startup Script
# Location: scripts/start_all.sh
# Purpose: Start backend + frontend with optional dev mode and detach mode.
# Usage:
#   ./scripts/start_all.sh          - 正常启动（需要登录）
#   ./scripts/start_all.sh --dev    - 开发模式（跳过认证）

set -e

cd "$(dirname "$0")/.."
PROJECT_ROOT=$(pwd)
LOGS_DIR="$PROJECT_ROOT/logs"
PIDS_FILE="$PROJECT_ROOT/.pids"
HTTP_STARTUP_TIMEOUT=20

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# 解析参数
DEV_MODE=false
DETACH_MODE=false
for arg in "$@"; do
    case "$arg" in
        --dev|-d)
            DEV_MODE=true
            ;;
        --detach|-b)
            DETACH_MODE=true
            ;;
    esac
done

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

# 等待 HTTP 服务就绪
wait_for_http() {
    local url=$1
    local name=$2
    local timeout=${3:-$HTTP_STARTUP_TIMEOUT}
    local start_ts
    start_ts=$(date +%s)

    while true; do
        local code
        code=$(curl -s -o /dev/null -w "%{http_code}" "$url" || true)
        if [[ "$code" =~ ^2|^3 ]]; then
            echo -e "  ${GREEN}${name} ready (${code})${NC}"
            return 0
        fi

        local now_ts
        now_ts=$(date +%s)
        if [ $((now_ts - start_ts)) -ge "$timeout" ]; then
            echo -e "${RED}${name} failed to respond within ${timeout}s${NC}"
            return 1
        fi
        sleep 1
    done
}

# 读取前端 API_BASE 配置
resolve_frontend_api_base() {
    local env_file="$PROJECT_ROOT/frontend/.env"
    local base="${VITE_API_BASE:-}"

    if [ -z "$base" ] && [ -f "$env_file" ]; then
        base=$(grep -E '^VITE_API_BASE=' "$env_file" | tail -n 1 | sed 's/^VITE_API_BASE=//' | tr -d '"')
    fi

    if [ -z "$base" ]; then
        base="/api/v1"
    fi

    echo "$base"
}

# 推导健康检查 URL
resolve_health_url() {
    local base="$1"
    if [[ "$base" == */api/v1 ]]; then
        echo "${base%/api/v1}/health"
    elif [[ "$base" == */api ]]; then
        echo "${base%/api}/health"
    else
        echo "${base%/}/health"
    fi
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

if [ "$DETACH_MODE" = false ]; then
    trap cleanup INT TERM
fi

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

if [ "$DETACH_MODE" = true ]; then
    nohup python -m uvicorn app.main:app --reload --host 0.0.0.0 --port $BACKEND_PORT --log-level info \
        > "$LOGS_DIR/backend_console.log" 2>&1 &
else
    python -m uvicorn app.main:app --reload --host 0.0.0.0 --port $BACKEND_PORT --log-level info \
        > "$LOGS_DIR/backend_console.log" 2>&1 &
fi
BACKEND_PID=$!

echo -e "  ${GREEN}Backend PID: $BACKEND_PID, Port: $BACKEND_PORT${NC}"
if [ "$DEV_MODE" = true ]; then
    echo -e "  ${YELLOW}Auth: DISABLED (SKIP_AUTH=true)${NC}"
fi

# 等待后端启动并健康检查
sleep 1
if ! kill -0 $BACKEND_PID 2>/dev/null; then
    echo -e "${RED}Backend failed to start. Check $LOGS_DIR/backend_console.log${NC}"
    exit 1
fi
if ! wait_for_http "http://localhost:$BACKEND_PORT/health" "Backend"; then
    tail -n 60 "$LOGS_DIR/backend_console.log" | sed 's/^/  /'
    kill $BACKEND_PID 2>/dev/null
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
FRONTEND_API_BASE=$(resolve_frontend_api_base)

# 如果 VITE_API_BASE 指向本机但端口不一致，则自动修正为当前后端端口
if [[ "$FRONTEND_API_BASE" =~ ^http://(localhost|127\.0\.0\.1|0\.0\.0\.0):([0-9]+) ]]; then
    FRONTEND_API_PORT="${BASH_REMATCH[2]}"
    if [ "$FRONTEND_API_PORT" != "$BACKEND_PORT" ]; then
        echo -e "${YELLOW}  Detected VITE_API_BASE port mismatch (${FRONTEND_API_PORT} != ${BACKEND_PORT}); overriding for this run${NC}"
        FRONTEND_API_BASE="http://localhost:${BACKEND_PORT}/api/v1"
    fi
fi

export VITE_API_BASE="$FRONTEND_API_BASE"

if [ "$DETACH_MODE" = true ]; then
    nohup npm run dev -- --host 0.0.0.0 --port $FRONTEND_PORT > "$LOGS_DIR/frontend_console.log" 2>&1 &
else
    npm run dev -- --host 0.0.0.0 --port $FRONTEND_PORT > "$LOGS_DIR/frontend_console.log" 2>&1 &
fi
FRONTEND_PID=$!

echo -e "  ${GREEN}Frontend PID: $FRONTEND_PID, Port: $FRONTEND_PORT${NC}"
echo -e "  ${GREEN}Proxy /api -> http://localhost:$BACKEND_PORT${NC}"

# 等待前端启动并健康检查
sleep 1
if ! kill -0 $FRONTEND_PID 2>/dev/null; then
    echo -e "${RED}Frontend failed to start. Check $LOGS_DIR/frontend_console.log${NC}"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi
if ! wait_for_http "http://localhost:$FRONTEND_PORT/" "Frontend"; then
    tail -n 60 "$LOGS_DIR/frontend_console.log" | sed 's/^/  /'
    kill $FRONTEND_PID 2>/dev/null
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

# 验证前端能够访问后端
if [[ "$VITE_API_BASE" == /* ]]; then
    if ! wait_for_http "http://localhost:$FRONTEND_PORT/api/v1/health" "Frontend->Backend"; then
        echo -e "${RED}Frontend cannot reach backend via proxy (/api)${NC}"
        tail -n 60 "$LOGS_DIR/frontend_console.log" | sed 's/^/  /'
        kill $FRONTEND_PID 2>/dev/null
        kill $BACKEND_PID 2>/dev/null
        exit 1
    fi
else
    API_HEALTH_URL=$(resolve_health_url "$VITE_API_BASE")
    if ! wait_for_http "$API_HEALTH_URL" "API Base"; then
        echo -e "${RED}API Base unreachable: $API_HEALTH_URL${NC}"
        tail -n 60 "$LOGS_DIR/frontend_console.log" | sed 's/^/  /'
        kill $FRONTEND_PID 2>/dev/null
        kill $BACKEND_PID 2>/dev/null
        exit 1
    fi
fi

# 轻量 API 业务可达性检查（仅校验连通性）
CUSTOMERS_CODE=$(curl -s -o /dev/null -w "%{http_code}" "http://localhost:$FRONTEND_PORT/api/v1/customers" || true)
if [[ "$CUSTOMERS_CODE" != "200" && "$CUSTOMERS_CODE" != "401" && "$CUSTOMERS_CODE" != "403" ]]; then
    echo -e "${RED}API smoke check failed (customers): ${CUSTOMERS_CODE}${NC}"
    tail -n 60 "$LOGS_DIR/backend_console.log" | sed 's/^/  /'
    tail -n 60 "$LOGS_DIR/frontend_console.log" | sed 's/^/  /'
    kill $FRONTEND_PID 2>/dev/null
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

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
echo "  Stop: ./scripts/stop_all.sh or Ctrl+C"
echo "========================================"

if [ "$DETACH_MODE" = true ]; then
    echo "  Detached mode: processes will keep running in background."
    exit 0
fi

# 等待进程
wait $BACKEND_PID $FRONTEND_PID

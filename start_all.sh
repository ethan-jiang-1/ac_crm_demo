#!/bin/bash
# CRM System Startup Script
# Starts both backend and frontend services
#
# Usage:
#   ./start_all.sh          - 正常启动（需要登录）
#   ./start_all.sh --dev    - 开发模式（跳过认证）

cd "$(dirname "$0")"

PROJECT_ROOT=$(pwd)
LOGS_DIR="$PROJECT_ROOT/logs"

# 解析参数
DEV_MODE=false
if [ "$1" = "--dev" ] || [ "$1" = "-d" ]; then
    DEV_MODE=true
fi

# Create logs directory
mkdir -p "$LOGS_DIR"

echo "========================================"
echo "CRM System Startup"
echo "========================================"
echo "Logs directory: $LOGS_DIR"

if [ "$DEV_MODE" = true ]; then
    echo ""
    echo "🛠️  DEVELOPMENT MODE (Auth Disabled)"
    echo "   所有API请求将自动使用开发用户"
fi

echo ""

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "Shutting down services..."
    if [ -n "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null
        echo "  - Backend stopped"
    fi
    if [ -n "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID 2>/dev/null
        echo "  - Frontend stopped"
    fi
    echo "========================================"
    exit 0
}

trap cleanup INT TERM

# Start Backend
echo "Starting Backend..."
cd "$PROJECT_ROOT/backend"
source venv/bin/activate

# 设置环境变量
if [ "$DEV_MODE" = true ]; then
    export SKIP_AUTH=true
    export ENV=dev
else
    export SKIP_AUTH=false
fi

# Start backend server
python -m uvicorn app.main:app --reload --port 8000 --log-level info > "$LOGS_DIR/backend_console.log" 2>&1 &
BACKEND_PID=$!

echo "  Backend PID: $BACKEND_PID"
echo "  API URL: http://localhost:8000"
echo "  API Docs: http://localhost:8000/docs"
if [ "$DEV_MODE" = true ]; then
    echo "  Auth: DISABLED ⚠️"
fi
echo ""

# Wait for backend to start
sleep 2

# Start Frontend
echo "Starting Frontend..."
cd "$PROJECT_ROOT/frontend"

npm run dev > "$LOGS_DIR/frontend_console.log" 2>&1 &
FRONTEND_PID=$!

echo "  Frontend PID: $FRONTEND_PID"
echo "  App URL: http://localhost:3001"
echo ""

echo "========================================"
echo "All services started!"
echo ""
if [ "$DEV_MODE" = true ]; then
    echo "🚀 快速访问: http://localhost:3001/customers"
    echo "   (无需登录，直接使用)"
else
    echo "🔒 需要登录后使用"
    echo "   登录页: http://localhost:3001/login"
fi
echo ""
echo "Log files:"
echo "  - $LOGS_DIR/api.log (API requests)"
echo "  - $LOGS_DIR/error.log (Errors)"
echo "  - $LOGS_DIR/database.log (DB queries)"
echo ""
echo "Press Ctrl+C to stop all services"
echo "========================================"

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID

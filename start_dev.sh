#!/bin/bash
# Development startup script with automatic port selection

echo "╔════════════════════════════════════════════════════════════╗"
echo "║     CRM Development Server Startup                         ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to find free port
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

# Kill existing processes
echo "🧹 Cleaning up existing processes..."
pkill -f "uvicorn app.main:app" 2>/dev/null || true
sleep 2

cd "$(dirname "$0")"

# Find backend port
echo "🔍 Finding available backend port (8000-8100)..."
BACKEND_PORT=$(find_free_port 8000 8100)
if [ -z "$BACKEND_PORT" ]; then
    echo "❌ No free ports in range 8000-8100"
    exit 1
fi
echo -e "${GREEN}✅ Backend will use port: $BACKEND_PORT${NC}"

# Start backend
echo ""
echo "🚀 Starting Backend..."
cd backend
source venv/bin/activate
export BACKEND_PORT=$BACKEND_PORT
uvicorn app.main:app --host 0.0.0.0 --port $BACKEND_PORT --reload &
BACKEND_PID=$!
cd ..

echo -e "${GREEN}✅ Backend PID: $BACKEND_PID${NC}"
echo "   API Docs: http://localhost:$BACKEND_PORT/docs"

# Wait for backend to start
sleep 3

# Check if backend is running
if ! kill -0 $BACKEND_PID 2>/dev/null; then
    echo "❌ Backend failed to start"
    exit 1
fi

# Find frontend port
echo ""
echo "🔍 Finding available frontend port (3000-3100)..."
FRONTEND_PORT=$(find_free_port 3000 3100)
if [ -z "$FRONTEND_PORT" ]; then
    echo "❌ No free ports in range 3000-3100"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi
echo -e "${GREEN}✅ Frontend will use port: $FRONTEND_PORT${NC}"

# Start frontend
echo ""
echo "🚀 Starting Frontend..."
cd frontend
export BACKEND_PORT=$BACKEND_PORT
npm run dev -- --port $FRONTEND_PORT &
FRONTEND_PID=$!
cd ..

echo -e "${GREEN}✅ Frontend PID: $FRONTEND_PID${NC}"
echo "   URL: http://localhost:$FRONTEND_PORT"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo -e "${GREEN}🎉 Both servers started!${NC}"
echo ""
echo "📚 Backend API:  http://localhost:$BACKEND_PORT/docs"
echo "🌐 Frontend:     http://localhost:$FRONTEND_PORT"
echo ""
echo "Press Ctrl+C to stop both servers"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Wait for interrupt
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit 0" INT
tail -f /dev/null

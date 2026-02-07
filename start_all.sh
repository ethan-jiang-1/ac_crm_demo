#!/bin/bash
# CRM System Startup Script
# Starts both backend and frontend services

cd "$(dirname "$0")"

PROJECT_ROOT=$(pwd)
LOGS_DIR="$PROJECT_ROOT/logs"

# Create logs directory
mkdir -p "$LOGS_DIR"

echo "========================================"
echo "CRM System Startup"
echo "========================================"
echo "Logs directory: $LOGS_DIR"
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

# Run database seed if needed (optional)
# python scripts/seed_complete.py > "$LOGS_DIR/seed.log" 2>&1 &

# Start backend server
python -m uvicorn app.main:app --reload --port 8000 --log-level info > "$LOGS_DIR/backend_console.log" 2>&1 &
BACKEND_PID=$!

echo "  Backend PID: $BACKEND_PID"
echo "  API URL: http://localhost:8000"
echo "  API Docs: http://localhost:8000/docs"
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
echo "Log files:"
echo "  - $LOGS_DIR/api.log (API requests)"
echo "  - $LOGS_DIR/error.log (Errors)"
echo "  - $LOGS_DIR/database.log (DB queries)"
echo "  - $LOGS_DIR/backend_console.log (Backend console)"
echo "  - $LOGS_DIR/frontend_console.log (Frontend console)"
echo ""
echo "Press Ctrl+C to stop all services"
echo "========================================"

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID

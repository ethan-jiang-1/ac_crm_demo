#!/bin/bash
# CRM System Stop Script
# Stops both backend and frontend services
# Works regardless of how they were started

cd "$(dirname "$0")"

echo "========================================"
echo "CRM System Stop"
echo "========================================"
echo ""

# Function to kill process on port
kill_port() {
    local port=$1
    local name=$2
    
    # Find PID using the port
    local pids=$(lsof -t -i :$port 2>/dev/null)
    
    if [ -n "$pids" ]; then
        echo "Stopping $name (port $port)..."
        echo "$pids" | xargs -I {} sh -c 'kill -9 {} 2>/dev/null && echo "  Killed process {}" || echo "  Failed to kill {}"'
        sleep 1
        
        # Verify port is released
        if lsof -i :$port 2>/dev/null | grep -q LISTEN; then
            echo "  ⚠️  Port $port still in use"
            return 1
        else
            echo "  ✅ Port $port released"
            return 0
        fi
    else
        echo "$name (port $port): Not running"
        return 0
    fi
}

# Function to kill process by pattern
kill_pattern() {
    local pattern=$1
    local name=$2
    
    local pids=$(pgrep -f "$pattern" 2>/dev/null)
    
    if [ -n "$pids" ]; then
        echo "Stopping $name..."
        echo "$pids" | xargs -I {} sh -c 'kill -9 {} 2>/dev/null && echo "  Killed process {}" || true'
        return 0
    else
        echo "$name: Not running"
        return 0
    fi
}

echo "1. Stopping Backend (port 8000)..."
kill_port 8000 "Backend"

echo ""
echo "2. Stopping Frontend (port 3001)..."
kill_port 3001 "Frontend"

echo ""
echo "3. Cleaning up remaining processes..."
kill_pattern "uvicorn.*main:app" "Backend (uvicorn)"
kill_pattern "python.*main:app" "Backend (python)"
kill_pattern "vite" "Frontend (vite)"
kill_pattern "node.*vite" "Frontend (node)"

echo ""
echo "========================================"
echo "Final Status"
echo "========================================"

# Check final status
backend_ok=true
frontend_ok=true

if lsof -i :8000 2>/dev/null | grep -q LISTEN; then
    echo "❌ Backend (port 8000): Still running"
    backend_ok=false
else
    echo "✅ Backend (port 8000): Stopped"
fi

if lsof -i :3001 2>/dev/null | grep -q LISTEN; then
    echo "❌ Frontend (port 3001): Still running"
    frontend_ok=false
else
    echo "✅ Frontend (port 3001): Stopped"
fi

echo ""
if [ "$backend_ok" = true ] && [ "$frontend_ok" = true ]; then
    echo "✅ All services stopped successfully!"
    exit 0
else
    echo "⚠️  Some services could not be stopped. You may need to kill them manually:"
    echo "   lsof -i :8000  # Check backend"
    echo "   lsof -i :3001  # Check frontend"
    exit 1
fi

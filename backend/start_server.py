#!/usr/bin/env python3
"""Start server with automatic port selection.

Finds first available port in range 8000-8100.
"""
import socket
import sys
import os

# Add project to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import app
import uvicorn


def find_free_port(start=8000, end=8100):
    """Find first free port in range."""
    for port in range(start, end + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(('0.0.0.0', port))
                return port
            except OSError:
                continue
    raise RuntimeError(f"No free ports in range {start}-{end}")


if __name__ == "__main__":
    # Try to find free port
    try:
        port = find_free_port(8000, 8100)
        print(f"🚀 Starting server on port {port}...")
        print(f"📚 API Docs: http://localhost:{port}/docs")
        uvicorn.run(app, host="0.0.0.0", port=port, reload=True)
    except RuntimeError as e:
        print(f"❌ {e}")
        sys.exit(1)

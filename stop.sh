#!/bin/bash
cd "$(dirname "$0")"

PID_FILE=".server.pid"

if [ ! -f "$PID_FILE" ]; then
    echo "No PID file found — server may not be running."
    exit 1
fi

PID=$(cat "$PID_FILE")
if kill -0 "$PID" 2>/dev/null; then
    kill "$PID"
    rm "$PID_FILE"
    echo "✓ Server stopped (PID: $PID)"
else
    echo "No process with PID $PID (stale PID file removed)"
    rm "$PID_FILE"
fi

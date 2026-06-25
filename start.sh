#!/bin/bash
set -e
cd "$(dirname "$0")"

PORT=5001
PID_FILE=".server.pid"
LOG_FILE="server.log"

# Already running?
if [ -f "$PID_FILE" ]; then
    PID=$(cat "$PID_FILE")
    if kill -0 "$PID" 2>/dev/null; then
        echo "Server already running (PID: $PID)"
        echo "  → http://localhost:$PORT"
        exit 0
    else
        rm "$PID_FILE"
    fi
fi

# Create venv if needed
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate
pip install -q -r requirements.txt

echo "Starting server on port $PORT..."
nohup python app.py > "$LOG_FILE" 2>&1 &
echo $! > "$PID_FILE"

sleep 1
if kill -0 "$(cat $PID_FILE)" 2>/dev/null; then
    echo "✓ Server started (PID: $(cat $PID_FILE))"
    echo "  URL: http://localhost:$PORT"
    echo "  Log: tail -f $LOG_FILE"
else
    echo "✗ Server failed to start. Check $LOG_FILE:"
    tail -20 "$LOG_FILE"
    rm -f "$PID_FILE"
    exit 1
fi

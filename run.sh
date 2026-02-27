#!/bin/bash
# Emotion Awareness Bot - Server Run Script

if [ ! -d "venv" ]; then
    echo "ERROR: Virtual environment not found!"
    echo "Please run setup.sh first"
    exit 1
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo ""
echo "==============================================="
echo "Starting Emotion Awareness Bot"
echo "==============================================="
echo ""
echo "Flask server starting..."
echo "Open your browser to: http://localhost:5000"
echo ""
echo "Press CTRL+C to stop the server"
echo ""

cd backend
python3 app.py

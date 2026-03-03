#!/bin/bash
# Emotion Awareness Bot - Raspberry Pi Quick Setup
# Run this AFTER transferring files to Pi:
# bash setup_pi.sh

set -e

echo "=================================================="
echo "  Emotion Awareness Bot - Pi Setup"
echo "=================================================="
echo ""

# Update system
echo "[1/6] Updating system..."
sudo apt update
sudo apt upgrade -y

# Install Python dependencies
echo "[2/6] Installing Python dependencies..."
sudo apt install -y python3-pip python3-venv python3-dev
sudo apt install -y libopenjp2-7 libtiff5 libjasper-dev
sudo apt install -y libharfbuzz0b libwebpf7
sudo apt install -y libatlas-base-dev libblas3 liblapack3

# Install camera support
echo "[3/6] Installing camera support..."
sudo apt install -y libcamera-tools python3-libcamera python3-picamera2

# Install audio support
echo "[4/6] Installing audio support..."
sudo apt install -y alsa-utils pulseaudio

# Create virtual environment
echo "[5/6] Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip setuptools wheel

# Install ML packages (takes time!)
echo "[6/6] Installing ML packages (this takes 15-20 minutes)..."
pip install numpy opencv-python
pip install tensorflow
pip install -r requirements.txt --no-cache-dir

echo ""
echo "=================================================="
echo "  Setup Complete!"
echo "=================================================="
echo ""
echo "Next steps:"
echo "1. Verify .env has your OpenAI API key:"
echo "   cat .env"
echo ""
echo "2. Test camera:"
echo "   python3 -c \"import cv2; print('Camera: OK' if cv2.VideoCapture(0).isOpened() else 'Camera: FAILED')\""
echo ""
echo "3. Start server:"
echo "   source venv/bin/activate"
echo "   python3 run.py"
echo ""
echo "4. Access from browser:"
echo "   http://10.21.21.211:5000"
echo ""

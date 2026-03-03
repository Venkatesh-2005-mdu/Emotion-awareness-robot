#!/bin/bash
# Emotion Awareness Bot - Raspberry Pi Auto Setup Script
# Run: bash pi_setup_auto.sh

set -e

echo "=================================================="
echo "  Emotion Awareness Bot - Raspberry Pi Setup"
echo "=================================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Step 1: Update System
echo -e "${YELLOW}[1/8]${NC} Updating system packages..."
sudo apt update
sudo apt upgrade -y

# Step 2: Install Python & Dependencies
echo -e "${YELLOW}[2/8]${NC} Installing Python and system dependencies..."
sudo apt install -y \
    python3 python3-pip python3-venv \
    git curl wget build-essential \
    libatlas-base-dev libjasper-dev libtiff5 libjasper1 \
    libharfbuzz0b libwebpf7 libatlas3-base libblas3 liblapack3 \
    libhdf5-dev libharfbuzz-dev libwebp-dev \
    libcamera-tools python3-picamera2 \
    alsa-utils pulseaudio

echo -e "${GREEN}✓ System setup complete${NC}"

# Step 3: Clone Project (if not already here)
if [ ! -d "zenith-rovote" ]; then
    echo -e "${YELLOW}[3/8]${NC} Cloning project from GitHub..."
    # Replace with your actual repo URL
    # git clone https://github.com/yourusername/zenith-rovote.git
    cd zenith-rovote
else
    echo -e "${YELLOW}[3/8]${NC} Project directory already exists, skipping clone..."
    cd zenith-rovote
fi

# Step 4: Create Virtual Environment
echo -e "${YELLOW}[4/8]${NC} Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Step 5: Upgrade pip
echo -e "${YELLOW}[5/8]${NC} Upgrading pip and setuptools..."
pip install --upgrade pip setuptools wheel

# Step 6: Install ML dependencies first
echo -e "${YELLOW}[6/8]${NC} Installing ML frameworks (this may take 10-15 minutes)..."
pip install numpy
pip install opencv-python
pip install tensorflow
pip install --no-cache-dir -r requirements.txt

echo -e "${GREEN}✓ All Python packages installed${NC}"

# Step 7: Enable I2C for OLED
echo -e "${YELLOW}[7/8]${NC} Enabling I2C for OLED display..."
sudo raspi-config nonint do_i2c 0  # Enable I2C
echo -e "${GREEN}✓ I2C enabled${NC}"

# Step 8: Create systemd service
echo -e "${YELLOW}[8/8]${NC} Creating auto-start service..."

sudo tee /etc/systemd/system/emotion-bot.service > /dev/null << EOF
[Unit]
Description=Emotion Awareness Bot
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=$(pwd)
ExecStart=$(pwd)/venv/bin/python3 run.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable emotion-bot.service

echo -e "${GREEN}✓ Auto-start service created${NC}"

# Final checks
echo ""
echo -e "${GREEN}=================================================="
echo -e "  Setup Complete!${NC}"
echo -e "${GREEN}==================================================${NC}"
echo ""
echo "📋 Next Steps:"
echo "1. Edit .env file and add your OpenAI API key:"
echo "   nano .env"
echo ""
echo "2. Test connections:"
echo "   python3 -c \"import cv2; print('Camera OK')\" "
echo "   arecord -d 3 test.wav && aplay test.wav"
echo ""
echo "3. Start the server:"
echo "   python3 run.py"
echo ""
echo "4. Access from any device:"
echo "   http://$(hostname -I | awk '{print $1}'):5000"
echo ""
echo "5. For OLED display, check connection:"
echo "   i2cdetect -y 1"
echo ""
echo "6. To enable auto-start on boot:"
echo "   sudo systemctl start emotion-bot.service"
echo "   sudo systemctl status emotion-bot.service"
echo ""

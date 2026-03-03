# 🔧 Emotion Awareness Bot - Raspberry Pi Setup Guide

## Prerequisites
- Raspberry Pi 4B or 5 (recommend 4GB+ RAM)
- USB Webcam
- Optional: 128x64 I2C OLED Display
- MicroSD Card (32GB recommended)
- Power supply (5V 3A minimum)
- Ethernet or WiFi connection

---

## 📋 Step 1: Install Raspberry Pi OS

1. **Download Raspberry Pi Imager:**
   - https://www.raspberrypi.com/software/

2. **Flash OS to MicroSD:**
   - Select: **Raspberry Pi OS Lite** (Bookworm 32-bit)
   - Select your microSD card
   - Click Write (wait ~5 minutes)

3. **First Boot:**
   - Insert microSD into Pi
   - Connect power
   - Connect via Network Cable or WiFi

---

## 🖥️ Step 2: SSH into Raspberry Pi

### From Windows (PowerShell):
```powershell
ssh pi@192.168.x.x
# Default password: raspberry
# Change it: passwd
```

### From Mac/Linux:
```bash
ssh pi@192.168.x.x
```

Find Pi's IP address:
```bash
hostname -I
```

---

## 🐍 Step 3: Update System & Install Python

```bash
sudo apt update && sudo apt upgrade -y

# Install Python 3.11+
sudo apt install -y python3 python3-pip python3-venv

# Install system dependencies
sudo apt install -y \
    git \
    curl \
    wget \
    build-essential \
    libatlas-base-dev \
    libjasper-dev \
    libtiff5 \
    libjasper1 \
    libharfbuzz0b \
    libwebpf7 \
    libatlas3-base \
    libblas3 \
    liblapack3 \
    libhdf5-dev \
    libharfbuzz-dev \
    libwebp-dev

# For camera support
sudo apt install -y libcamera-tools python3-picamera2

# For audio (microphone + speaker)
sudo apt install -y alsa-utils pulseaudio
```

---

## 📦 Step 4: Clone Project & Setup

```bash
# Create projects directory
mkdir -p ~/projects
cd ~/projects

# Clone from GitHub (replace with your repo)
git clone https://github.com/yourusername/zenith-rovote.git
cd zenith-rovote

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install requirements (IMPORTANT: Install in order)
pip install numpy opencv-python
pip install tensorflow
pip install -r requirements.txt
```

---

## ⚙️ Step 5: Configure for Raspberry Pi

### Update `.env` file:
```bash
nano .env
```

Add/modify:
```env
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-3.5-turbo

# Pi-specific settings
PI_MODE=True
USE_OLED_DISPLAY=True
CAMERA_TYPE=libcamera
AUDIO_DEVICE=default
```

Save: `Ctrl+X → Y → Enter`

### Update `backend/app.py` for Pi camera:
```bash
# Edit the camera initialization
nano backend/app.py
```

Change:
```python
# From Windows: cv2 camera
# To Raspberry Pi: picamera2
from picamera2 import Picamera2
```

---

## 📺 Step 6: OLED Display Setup (Optional)

### If you have 128x64 I2C OLED:

```bash
# Enable I2C
sudo raspi-config
# Navigate to: Interfacing Options → I2C → Enable

# Install OLED libraries
pip install adafruit-circuitpython-ssd1306 adafruit-circuitpython-ads1x15

# Check if OLED is detected
i2cdetect -y 1
# Should show device at address 3C or 3D

# Enable OLED in app.py:
```

In `backend/app.py`, change:
```python
oled_display = OLEDDisplay(debug=False)  # Now enabled for actual Pi
```

---

## 🎤 Step 7: USB Camera & Audio Setup

### Test USB Camera:
```bash
# List cameras
ls -la /dev/video*

# Test with libcamera
libcamera-still -o test.jpg

# Or with OpenCV
python3 -c "import cv2; cap = cv2.VideoCapture(0); print('Camera OK' if cap.isOpened() else 'Camera failed')"
```

### Test Audio Recording:
```bash
# Record 5 second test
arecord -d 5 test.wav

# Play back
aplay test.wav
```

### Set Default Audio Device:
```bash
alsamixer
# Select your USB audio device as default
```

---

## 🚀 Step 8: Start the Server

```bash
# Activate venv (if not already)
source venv/bin/activate

# Run Flask server
python3 run.py

# Or with nohup to keep running after SSH disconnect
nohup python3 run.py > server.log 2>&1 &
tail -f server.log
```

Access from any device on network:
```
http://<pi-ip>:5000
```

Find Pi IP:
```bash
hostname -I
```

---

## 🔄 Step 9: Auto-Start on Boot (Optional)

Create systemd service:

```bash
sudo nano /etc/systemd/system/emotion-bot.service
```

Paste:
```ini
[Unit]
Description=Emotion Awareness Bot
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/projects/zenith-rovote
ExecStart=/home/pi/projects/zenith-rovote/venv/bin/python3 run.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable service:
```bash
sudo systemctl enable emotion-bot.service
sudo systemctl start emotion-bot.service

# Check status
sudo systemctl status emotion-bot.service

# View logs
journalctl -u emotion-bot.service -f
```

---

## 🧪 Step 10: Test Everything

```bash
# Test 1: Face detection
python3 -c "from backend.face_detector import FaceDetectionEngine; print('Face detector OK')"

# Test 2: Emotion detection
python3 -c "from backend.emotion_detector_deepface import EmotionDetector; print('Emotion detector OK')"

# Test 3: Audio
python3 -c "from backend.speech_processor import SpeechProcessor; print('Audio processor OK')"

# Test 4: OpenAI
python3 -c "from backend.openai_integration import EmotionAwareAI; ai = EmotionAwareAI(); print('OpenAI OK' if ai.client else 'API key missing')"

# Test 5: OLED (if you have one)
python3 -c "from backend.oled_display import OLEDDisplay; d = OLEDDisplay(); d.show_emotion_response('Happy', 'Test!', 0.95)"
```

---

## 📱 Access from Different Devices

### Local Network:
```
http://192.168.x.x:5000
```

### From Phone/Tablet:
Open browser → Enter Pi's IP address

### Remote Access (Optional - with ngrok):
```bash
pip install pyngrok
# Then use ngrok to expose Pi to internet
```

---

## ⚠️ Performance Tips for Raspberry Pi

1. **Disable GUI** (if using full OS):
   ```bash
   sudo raspi-config
   # Boot Options → Console (no GUI)
   ```

2. **Reduce Model Size:**
   ```python
   # In emotion_demo.py, use lighter model:
   speech_processor.initialize_whisper('tiny')  # Faster, less accurate
   ```

3. **Monitor Resources:**
   ```bash
   htop  # Monitor CPU/Memory
   vcgencmd measure_temp  # Check temperature
   ```

4. **Increase GPU Memory** (if using TensorFlow):
   ```bash
   sudo raspi-config
   # Advanced Options → GPU Memory → 512
   ```

---

## 🐛 Troubleshooting

### Camera Not Found:
```bash
# Check camera connection
sudo vcgencmd get_camera
# Should show: supported=1 detected=1

# Restart camera service
sudo systemctl restart libcamera-still
```

### Audio Not Working:
```bash
# List audio devices
arecord -l

# Restart audio
sudo systemctl restart pulseaudio
```

### OLED Not Showing:
```bash
# Check I2C devices
i2cdetect -y 1

# Check wiring (SCL, SDA, GND, VCC)
```

### Out of Memory:
```bash
# Check RAM usage
free -h

# Reduce Whisper model size or use mock responses
```

### Model Download Issues:
```bash
# Pre-download models on faster computer
# Then transfer to Pi via SCP:
scp -r models/* pi@192.168.x.x:~/projects/zenith-rovote/models/
```

---

## 📊 System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **CPU** | ARM Cortex-A72 | Cortex-A76 (Pi 5) |
| **RAM** | 2GB | 4GB+ |
| **Storage** | 16GB SD | 32GB+ SD |
| **Power** | 5V 2A | 5V 3A |
| **Network** | WiFi 5GHz | Gigabit Ethernet |
| **Python** | 3.9 | 3.11+ |

---

## 🎯 Final Checklist

- [ ] Raspberry Pi OS installed
- [ ] Python 3.11+ installed
- [ ] Project cloned to Pi
- [ ] Virtual environment created
- [ ] Requirements installed
- [ ] `.env` file configured with OpenAI key
- [ ] USB camera working
- [ ] USB microphone + speaker working
- [ ] OLED display connected (if applicable)
- [ ] Flask server starts without errors
- [ ] Web UI accessible from network
- [ ] Auto-start service enabled (optional)

---

## 🚀 Quick Start Command

```bash
# SSH into Pi
ssh pi@<pi-ip>

# Navigate to project
cd ~/projects/zenith-rovote

# Activate environment
source venv/bin/activate

# Start server
python3 run.py

# Access at: http://<pi-ip>:5000
```

---

**Happy emotion detection on Raspberry Pi! 🎉**

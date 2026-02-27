# Complete Installation & Setup Guide

## 📋 Table of Contents
1. [System Requirements](#system-requirements)
2. [Windows Installation](#windows-installation)
3. [Mac Installation](#mac-installation)
4. [Linux Installation](#linux-installation)
5. [Getting Your API Keys](#getting-your-api-keys)
6. [Verifying Installation](#verifying-installation)
7. [Troubleshooting](#troubleshooting)

---

## 🖥️ System Requirements

### Minimum Requirements
- **OS**: Windows 10+, macOS 10.14+, Ubuntu 18.04+
- **Python**: 3.8 or higher
- **RAM**: 8GB minimum (16GB recommended)
- **Storage**: 10GB free (for models)
- **Webcam**: USB or built-in
- **Microphone**: USB or built-in
- **Internet**: Required for cloud processing

### Recommended Specifications
- **OS**: Windows 11 / macOS 12+ / Ubuntu 22.04
- **Python**: 3.10 or 3.11
- **RAM**: 16GB+
- **GPU**: NVIDIA CUDA-capable (optional, for faster processing)
- **Storage**: SSD with 20GB+ free

---

## 🪟 Windows Installation

### Prerequisites
- Python 3.8+ (Download from https://www.python.org/)
- Git (optional, Download from https://git-scm.com/)
- OpenAI API Key

### Step-by-Step Installation

#### 1. Python Installation
```bash
# Download from https://www.python.org/

# During installation:
# ✓ Check "Add Python to PATH"
# ✓ Click "Install Now"

# Verify installation
python --version
pip --version
```

#### 2. Project Setup
```bash
# Navigate to project folder or download it
cd C:\Zenith_rovote

# OR if you have git:
git clone https://github.com/yourusername/Zenith_rovote.git
cd Zenith_rovote
```

#### 3. Automatic Setup (Recommended)
```bash
# Run the setup batch file
setup.bat

# This will:
# ✓ Create virtual environment
# ✓ Install all dependencies
# ✓ Download models
# ✓ Create .env template
```

#### 4. Manual Setup (Alternative)
```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Initialize whisper
python -c "import whisper; whisper.load_model('base')"
```

#### 5. Configure API Keys
```bash
# Copy template to .env
copy .env.template .env

# Edit .env file
notepad .env

# Add your OpenAI API key:
OPENAI_API_KEY=sk-your-actual-key-here
```

#### 6. Start Server
```bash
# Using batch file (easiest)
run.bat

# OR manually
venv\Scripts\activate
cd backend
python app.py
```

#### 7. Open Web UI
```
http://localhost:5000
```

---

## 🍎 Mac Installation

### Prerequisites
- Homebrew (recommended): `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`
- Python 3.8+
- OpenAI API Key

### Step-by-Step Installation

#### 1. Install Python (if not already installed)
```bash
# Using Homebrew
brew install python3

# Verify
python3 --version
pip3 --version
```

#### 2. Project Setup
```bash
# Navigate to project
cd ~/Zenith_rovote

# OR with git
git clone https://github.com/yourusername/Zenith_rovote.git
cd Zenith_rovote
```

#### 3. Automatic Setup
```bash
# Make setup script executable
chmod +x setup.sh

# Run setup
./setup.sh
```

#### 4. Manual Setup
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Download models
python3 -c "import whisper; whisper.load_model('base')"
```

#### 5. Configure API Keys
```bash
# Copy .env template
cp .env.template .env

# Edit with your editor
nano .env
# or
vi .env

# Add your key:
OPENAI_API_KEY=sk-your-key-here
```

#### 6. Start Server
```bash
# Using shell script
chmod +x run.sh
./run.sh

# OR manually
source venv/bin/activate
cd backend
python3 app.py
```

#### 7. Open Web UI
```
http://localhost:5000
```

---

## 🐧 Linux Installation

### Ubuntu/Debian

#### Prerequisites
```bash
# Update system
sudo apt-get update
sudo apt-get upgrade

# Install Python and dependencies
sudo apt-get install -y python3 python3-pip python3-venv python3-dev
sudo apt-get install -y build-essential libssl-dev libffi-dev

# Install audio libraries
sudo apt-get install -y pulseaudio alsa-utils portaudio19-dev
```

#### Installation Steps
```bash
# Clone project
cd ~
git clone https://github.com/yourusername/Zenith_rovote.git
cd Zenith_rovote

# Make scripts executable
chmod +x setup.sh run.sh download_models.sh

# Run automatic setup
./setup.sh

# Copy and edit .env
cp .env.template .env
nano .env
# Add your OpenAI API key
```

#### Start Server
```bash
./run.sh
```

### Raspberry Pi OS

#### Prerequisites
```bash
# Update system
sudo apt-get update
sudo apt-get upgrade

# Install Python
sudo apt-get install -y python3 python3-pip python3-venv

# Install audio & display libraries
sudo apt-get install -y portaudio19-dev python3-pyaudio
sudo apt-get install -y i2c-tools libi2c-dev

# Enable I2C
sudo raspi-config
# Interfacing Options > I2C > Yes
```

#### Installation
```bash
# Clone project
cd ~
git clone https://github.com/yourusername/Zenith_rovote.git
cd Zenith_rovote

# Setup
chmod +x setup.sh
./setup.sh

# Configure
cp .env.template .env
nano .env
```

#### Run
```bash
./run.sh
# OR for Pi-specific features:
python3 pi_scripts/pi_main.py
```

---

## 🔑 Getting Your API Keys

### OpenAI API Key

1. **Create Account**
   - Go to https://platform.openai.com/
   - Click "Sign up"
   - Use email or Google/Microsoft account

2. **Generate API Key**
   - Click profile → API keys
   - Click "Create new secret key"
   - Copy the key (save it somewhere safe!)

3. **Add to .env**
   ```ini
   OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxx
   ```

4. **Set Usage Limits (Recommended)**
   - Go to https://platform.openai.com/account/billing/overview
   - Set monthly spending limit
   - Set payment method

### Cost Estimates
- **Whisper**: $0.006 per minute
- **GPT-3.5 Turbo**: $0.0005 per 1K input tokens, $0.0015 per 1K output tokens
- **Typical Usage**: $0.10-0.50 per interaction

---

## ✅ Verifying Installation

### Check Python
```bash
python --version  # Windows
python3 --version # Mac/Linux

# Should be 3.8+
```

### Check Virtual Environment
```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

# Should show (venv) in your terminal
```

### Check Dependencies
```python
python -c "
import cv2, numpy, flask, tensorflow, whisper, pyttsx3, mediapipe
print('✓ All core dependencies installed')
"
```

### Test Flask Server
```bash
cd backend
python app.py

# Should show:
# * Running on http://0.0.0.0:5000
```

### Test Web UI
Open browser to: http://localhost:5000
- Should see colorful UI with buttons
- Click "Start Camera" - should work if camera is available
- Check browser console (F12) for any errors

---

## 🐛 Troubleshooting

### Python Issues

**'python command not found'**
```bash
# Check if Python is in PATH
python --version

# If not found, add to PATH:
# Windows: System Properties > Environment Variables > Add Python folder

# Mac/Linux: Check installation
which python3
```

**Wrong Python version**
```bash
# Check version
python --version

# Upgrade pip
python -m pip install --upgrade pip

# Use Python 3
python3 -m venv venv
```

### Virtual Environment Issues

**'venv' not recognized**
```bash
# Recreate virtual environment
rmdir venv  # Windows
rm -rf venv # Mac/Linux

python -m venv venv
venv\Scripts\activate
```

**'activate' command not found**
```bash
# Wrong path, try:
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate.bat  # Windows (Command Prompt)
venv\Scripts\Activate.ps1  # Windows (PowerShell)
```

### Installation Issues

**'pip install' fails**
```bash
# Clear pip cache
pip cache purge

# Upgrade pip
python -m pip install --upgrade pip

# Try installing again
pip install -r requirements.txt
```

**'No module named' error**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Reinstall
pip install -r requirements.txt
```

### Camera Issues

**Camera not detected**
```bash
# Windows: Check Device Manager
# Mac: System Preferences > Security & Privacy > Camera
# Linux: ls /dev/video*
```

**'Cannot access camera' error**
```python
# Test camera
python -c "
import cv2
cap = cv2.VideoCapture(0)
if cap.isOpened():
    print('✓ Camera works')
    cap.release()
else:
    print('✗ Camera not available')
"
```

### Audio Issues

**'No audio input device found'**
```bash
# Windows: Volume Mixer settings
# Mac: System Preferences > Sound
# Linux: Check ALSA
```

**PyAudio installation fails**
```bash
# Windows: Usually installs with pip automatically
# Mac: brew install portaudio && pip install pyaudio
# Linux (Ubuntu): sudo apt-get install portaudio19-dev python3-pyaudio
```

### API Key Issues

**'Invalid API key' error**
```bash
# Check .env file exists in root directory
ls -la .env  # or dir .env on Windows

# Check format (no quotes needed)
OPENAI_API_KEY=sk_xxxxxxxx

# Get new key from:
# https://platform.openai.com/api-keys
```

**'RateLimitError'**
```bash
# You've exceeded API rate limit. Options:
# 1. Wait a few minutes
# 2. Upgrade to paid plan at openai.com
# 3. Use smaller models (gpt-3.5-turbo is cheapest)
```

### Port Issues

**'Address already in use'**
```bash
# Change port in .env
PORT=5001

# OR kill process using port
# Windows: netstat -ano | findstr :5000
# Mac/Linux: lsof -i :5000 | kill -9 PID
```

### Model Download Issues

**'ModuleNotFoundError: No module named 'whisper'**
```bash
# Install specifically
pip install openai-whisper

# Download model
python -c "import whisper; whisper.load_model('base')"
```

**Slow model download**
```bash
# Use smaller model
WHISPER_MODEL=tiny  # in .env

# Or manually:
python -c "import whisper; whisper.load_model('tiny')"
```

### Windows-Specific Issues

**PowerShell execution policy**
```powershell
# If you get execution policy error:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Visual C++ missing**
```bash
# Download from Microsoft:
# https://support.microsoft.com/en-us/help/2977003
```

---

## 🆘 Getting Help

### Check Logs
```bash
# Logs are in:
# ./logs/ directory

# Check recent errors
tail -f logs/error.log
```

### Enable Debug Mode
```bash
# Set in .env
FLASK_DEBUG=True

# Restart server for detailed error messages
```

### Contact Support
1. Check README.md first
2. Review troubleshooting in this document
3. Check backend/app.py for API details
4. Enable debug mode and check console output

---

**Installation complete! 🎉**

Now read QUICKSTART.md for first-time usage.

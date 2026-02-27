# 📥 DEPENDENCIES & MODELS - DOWNLOAD GUIDE

## 🎯 What Needs to Be Downloaded

Your project structure is **100% complete**. Now you need to download:

### 1. Python Packages (45 total)
**Status**: ✅ Automated script included

Run one command and all packages are installed:
```bash
# Windows
setup.bat

# Mac/Linux
./setup.sh
```

**Packages Include**:
- TensorFlow 2.13.0
- OpenCV 4.6.0.66
- MediaPipe 0.8.11
- OpenAI Whisper
- Flask 2.3.0
- pyttsx3 2.90
- And 39 more...

### 2. Pre-trained Models

#### Whisper Model (300-3000 MB depending on size)
**Download**: Automatic with `setup.py`
```bash
python setup.py
```
Creates and downloads to: `~/.cache/whisper/`

**Model Sizes**:
- `tiny` (39 MB) - Fastest, lower accuracy
- `base` (140 MB) - Recommended, good balance
- `small` (466 MB) - Better accuracy, slower
- `medium` (1.5 GB) - High accuracy
- `large` (2.9 GB) - Highest accuracy

#### Emotion Detection Model
**Status**: Will download during `setup.py`
**Size**: ~100 MB
**Model**: FER+ trained on emotion dataset
**Location**: `models/emotion_model.h5`

### 3. TensorFlow & CUDA (Optional)

For GPU acceleration (NVIDIA cards only):
```bash
# Install CUDA toolkit from NVIDIA
# Install cuDNN runtime

# Then TensorFlow will use GPU automatically
# (already in requirements.txt: tensorflow==2.13.0)
```

**GPU Not Required** - CPU works fine for real-time processing

---

## 🚀 Installation Commands

### Option 1: Automated (Recommended) ⭐
```bash
# Windows
setup.bat

# Mac/Linux
chmod +x setup.sh
./setup.sh
```

**What it does**:
1. Creates Python virtual environment
2. Upgrades pip
3. Installs 45 Python packages (5-10 min)
4. Downloads Whisper model (2-5 min)
5. Creates .env template
6. Verifies installation

### Option 2: Manual
```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Download Whisper
python -c "import whisper; whisper.load_model('base')"

# Download emotion model (separate)
# This will be done automatically on first run
```

### Option 3: Docker (Advanced)
```dockerfile
FROM python:3.10
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "backend/app.py"]
```

---

## 📊 Storage Requirements

| Component | Size | Type |
|-----------|------|------|
| Python packages | 3-5 GB | Installed |
| Whisper (base) | 140 MB | Model |
| Emotion model | 100 MB | Model |
| TensorFlow | 1.5 GB | Installed with pip |
| Project files | 10 MB | Code |
| Temp/Logs | Variable | Runtime |
| **TOTAL** | **~5 GB** | **Minimum** |

**Recommended**: 10GB free space for models + cache

---

## ⏱️ Download Time Estimates

| Component | Download Time | Speed Required |
|-----------|---------------|-----------------|
| Python packages | 5-10 min | 10 Mbps+ |
| Whisper (base) | 2-5 min | 5 Mbps+ |
| Emotion model | 1-2 min | 5 Mbps+ |
| TensorFlow cache | 5-10 min | 10 Mbps+ |
| **TOTAL** | **15-30 min** | **10 Mbps+** |

---

## 🔑 API Keys Required

### OpenAI API Key
**Cost**: Free tier available with $5 credit
**Steps**:
1. Go to https://platform.openai.com/signup
2. Sign up with email/Google/Microsoft
3. Go to https://platform.openai.com/api-keys
4. Click "Create new secret key"
5. Copy the key
6. Paste in `.env` file

**Rate Limits** (Free tier):
- 3 requests/minute
- $5 total credit
- Resets monthly

---

## 🌐 Internet Requirements

**During Setup**:
- ✅ Needs internet to download packages
- ✅ Needs to access PyPI (Python Package Index)
- ✅ Needs to access OpenAI API

**After Setup**:
- ✅ Whisper transcription (cloud)
- ✅ OpenAI GPT responses (cloud)
- ✅ Local processing works offline

---

## ✅ Verification Checklist

After running setup, verify everything:

```bash
# Check Python version
python --version
# Should be 3.8+

# Check virtual environment activated
# (venv) should appear in terminal

# Check package installation
python -c "
import cv2, numpy, flask
import tensorflow, whisper, pyttsx3
print('✓ All packages installed')
"

# Check Whisper model
python -c "
import whisper
model = whisper.load_model('base')
print('✓ Whisper loaded')
"

# Check OpenCV/Camera
python -c "
import cv2
cap = cv2.VideoCapture(0)
print('✓ Camera available' if cap.isOpened() else '✗ Camera access denied')
cap.release()
"

# Check .env file
# File should exist in project root with OpenAI API key
```

---

## 🐛 Common Download Issues

### Issue: "ModuleNotFoundError: No module named 'X'"
**Solution**:
```bash
# Ensure virtual environment is active
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Reinstall package
pip install package_name
```

### Issue: "pip: command not found"
**Solution**:
```bash
# Use python -m pip
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Issue: Network timeout during download
**Solution**:
```bash
# Increase timeout
pip install --default-timeout=1000 -r requirements.txt

# Or use China mirror (if in China):
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Issue: Whisper model download fails
**Solution**:
```bash
# Manual download
python -c "import whisper; whisper.load_model('tiny')"

# If still fails, download manually:
# https://github.com/openai/whisper/releases
```

### Issue: "Permission denied" on Mac/Linux
**Solution**:
```bash
chmod +x setup.sh
chmod +x run.sh
./setup.sh
```

---

## 🎯 Quick Verification After Setup

```bash
# 1. Activate environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# 2. Go to project root
cd C:\Zenith_rovote

# 3. Test imports
python -c "
from backend.face_detector import FaceDetectionEngine
from backend.emotion_detector import EmotionDetector
from backend.speech_processor import SpeechProcessor
from backend.openai_integration import EmotionAwareAI
print('✓ All backend modules importable')
"

# 4. Check models exist or will download
ls models/  # Mac/Linux
dir models  # Windows

# 5. Try starting server
cd backend
python app.py
# Should show: * Running on http://0.0.0.0:5000

# 6. In browser, go to:
# http://localhost:5000
# Should see beautiful web UI
```

---

## 🚀 You're Ready to:

1. ✅ Run `setup.bat` or `./setup.sh`
2. ✅ Wait for downloads to complete (15-30 min)
3. ✅ Edit `.env` file with OpenAI API key
4. ✅ Run `run.bat` or `./run.sh`
5. ✅ Open http://localhost:5000
6. ✅ Start using emotion awareness bot!

---

## 📱 System Readiness

Check your system before running setup:

```bash
# Check Python
python --version  # Need 3.8+

# Check pip
pip --version

# Check free space
# Windows: C:\ properties
# Mac: About This Mac > Storage
# Linux: df -h

# Check internet speed
# https://speedtest.net/ (need 5+ Mbps)

# Check camera permissions
# Windows: Settings > Privacy > Camera
# Mac: System Preferences > Security > Camera
# Linux: ls -la /dev/video*
```

---

## ✨ Summary

**Your project is ready!** Just need to:

1. Download packages (automatic via setup)
2. Download models (automatic via setup)
3. Get OpenAI API key (5 minutes)
4. Run setup script (15-30 minutes)
5. Start server and use!

**Total time to first working demo: ~1 hour**

---

**Next Step**: Run `setup.bat` or `./setup.sh` in your terminal!

```bash
# Windows in Command Prompt:
cd C:\Zenith_rovote
setup.bat

# Mac/Linux in Terminal:
cd ~/Zenith_rovote
chmod +x setup.sh
./setup.sh
```

**Good luck! 🚀**

# QUICK START GUIDE

## 🚀 Get Started in 5 Minutes

### Step 1: Setup Environment
```bash
# Navigate to project directory
cd C:\Zenith_rovote

# Create virtual environment
python -m venv venv
venv\Scripts\activate
```

### Step 2: Install Dependencies
```bash
# Run setup script
python setup.py
```

This will:
- ✓ Install all Python packages
- ✓ Download Whisper model
- ✓ Download emotion detection model
- ✓ Create .env template

### Step 3: Configure API Keys
```bash
# Edit .env file
# Replace 'your_openai_api_key_here' with your actual API key from:
# https://platform.openai.com/api-keys

# Open in notepad
notepad .env
```

Paste your OpenAI API key:
```
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx
```

### Step 4: Start the Server
```bash
# Simple method - use run script
python run.py

# OR manually
cd backend
python app.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
 * WARNING in app.run_simple
```

### Step 5: Open Web UI
Open your browser and go to:
```
http://localhost:5000
```

---

## 🎯 First Time Usage

1. **Start Camera**
   - Click "Start Camera"
   - Check that you see video in the panel
   - Watch your face being detected

2. **Test Emotion Detection**
   - Make different facial expressions
   - Watch emotions change in the display
   - Try: smile (Happy), frown (Sad), raised eyebrows (Surprise)

3. **Record Audio**
   - Click "Start Recording"
   - Speak something: "Hello, I'm feeling great today"
   - Click "Stop Recording"
   - Wait for transcription to appear

4. **Generate Response**
   - Click "Generate AI Response"
   - Watch as AI generates emotion-aware response
   - Click "Convert to Speech"
   - Listen to the response

---

## 🔧 Troubleshooting

### Camera not working?
```bash
# Windows: Check Device Manager > Cameras
# Restart app: Stop then Start Camera
```

### Microphone not working?
```bash
# Windows: Check Sound Settings
# Run: python -c "import pyaudio; print('OK')"
```

### API Key errors?
```bash
# Check .env file is in root directory
# Verify no spaces in API key
# Get new key from: https://platform.openai.com/api-keys
```

### Model download failed?
```bash
# Manual download:
python -c "import whisper; whisper.load_model('base')"

# Check internet connection
```

### Port 5000 already in use?
```bash
# Change PORT in .env file
PORT=5001
# Then restart server
```

---

## 📚 Next Steps

- Read full README.md for advanced configuration
- Check backend/app.py for API documentation
- Explore pi_scripts/ for Raspberry Pi deployment
- Review config/settings.py for all available options

---

## 💡 Tips

- **Slow Transcription?** Use smaller Whisper model ('tiny')
  - Set `WHISPER_MODEL=tiny` in .env

- **Better Emotions?** Train custom model with labeled data

- **Deploy to Pi?** See README.md section "Raspberry Pi Deployment"

- **Share Results?** Check logs/ directory for session recordings

---

**Happy Emotion Detecting! 🎉**

For issues or questions, refer to README.md troubleshooting section.

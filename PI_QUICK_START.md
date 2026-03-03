# 🚀 QUICK START: Run on Raspberry Pi

## 📋 What You Need
- ✅ Raspberry Pi 4B or 5
- ✅ USB Webcam  
- ✅ USB Microphone + Speaker
- ✅ Ethernet or WiFi
- ✅ Raspberry Pi OS (Lite or Full)

---

## ⚡ 5-Minute Setup (From Windows)

### Step 1: Prepare Files
```powershell
# From PowerShell in C:\Zenith_rovote directory

# Make transfer script executable
icacls transfer_to_pi.bat /grant Everyone:F

# Run transfer script
.\transfer_to_pi.bat
```

This will prompt you for:
- Pi IP address (find with `hostname -I` on Pi)
- Pi username (default: `pi`)

### Step 2: SSH into Pi & Auto-Setup
```bash
ssh pi@192.168.x.x

cd ~/projects/zenith-rovote

bash pi_setup_auto.sh
# This takes 15-20 minutes (installing ML models)
```

### Step 3: Configure OpenAI
```bash
nano .env
# Replace: sk-your-api-key-here
# With your actual OpenAI API key

# Save: Ctrl+X → Y → Enter
```

### Step 4: Start Server
```bash
source venv/bin/activate
python3 run.py
```

### Step 5: Access from Browser
```
http://192.168.x.x:5000
```

---

## 🧪 Quick Tests

### Test Camera:
```bash
python3 -c "import cv2; cap = cv2.VideoCapture(0); print('✓ Camera OK' if cap.isOpened() else '✗ Camera FAILED')"
```

### Test Microphone:
```bash
arecord -d 3 test.wav && aplay test.wav
```

### Test Emotion Detection:
```bash
python3 emotion_demo.py
# Point your face at camera, press 'q' to quit
```

### Test AI Response:
```bash
python3 -c "from backend.openai_integration import EmotionAwareAI; ai = EmotionAwareAI(); print(ai.generate_response('Hello', 'Happy'))"
```

---

## 📱 Access from Different Devices

### Same Network:
```
http://192.168.x.x:5000
```

### Find Pi IP:
```bash
hostname -I
```

### From Phone/Tablet:
1. Open browser
2. Type Pi IP address
3. Done!

---

## 🔄 Enable Auto-Start on Boot

```bash
sudo systemctl start emotion-bot.service
sudo systemctl enable emotion-bot.service

# Check status:
sudo systemctl status emotion-bot.service

# View logs:
sudo journalctl -u emotion-bot.service -f
```

---

## 🎯 Complete Workflow

1. **Camera On** → Detects face & emotion
2. **Speak** → Microphone records message
3. **AI Responds** → Generates appropriate response
4. **Audio Output** → Plays response through speaker
5. **OLED Shows** → Emotion emoji + response text

---

## ⚠️ If Pi Runs Out of Memory

```bash
# Use faster/smaller Whisper model:
# In speech_processor.py change:
# 'base' → 'tiny'

# Or reduce DeepFace accuracy (faster):
# Use 'VGGFace2' instead of 'OpenFace'
```

---

## 🐛 Troubleshooting

### Can't SSH to Pi?
```bash
# Find Pi on network:
arp-scan --localnet

# Or use Pi Finder app for your OS
```

### Model Downloads Too Slow?
```bash
# Download on Windows first, then transfer:
scp -r models/* pi@192.168.x.x:~/projects/zenith-rovote/models/
```

### Out of Storage?
```bash
# Check disk space:
df -h

# Clean cache:
pip cache purge
rm -rf ~/.cache/torch
```

### Server Won't Start?
```bash
# Check logs:
python3 run.py 2>&1 | head -50

# Test imports:
python3 -c "from backend.face_detector import FaceDetectionEngine; print('OK')"
```

---

## 📊 Expected Performance

| Task | Time | Notes |
|------|------|-------|
| Emotion Detection | 100-200ms | Real-time video |
| Speech-to-Text | 1-3s | Whisper tiny/base |
| AI Response | 1-2s | OpenAI API call |
| Text-to-Speech | 1-2s | pyttsx3 |
| **Total** | **~5-8s** | Per interaction |

---

## 🎉 Success Checklist

- [ ] Pi connected to network
- [ ] Project files transferred
- [ ] Python virtual environment created
- [ ] All packages installed
- [ ] `.env` configured with API key
- [ ] Camera working
- [ ] Microphone + Speaker working
- [ ] Flask server running
- [ ] Web UI accessible from phone
- [ ] Emotion detection working
- [ ] AI responses generated
- [ ] Audio output playing
- [ ] OLED display showing (if applicable)

---

## 🚀 Now What?

You now have a fully functional **Emotion-Aware AI Assistant** running on Raspberry Pi!

- **Monitor happiness** with live emotion detection
- **Get personalized responses** from OpenAI
- **Hear responses** as speech
- **Display on OLED** for visual feedback

Perfect for:
- Mental health awareness tools
- Interactive chatbots
- Educational demonstrations
- Smart home integration
- Emotion-tracking projects

---

**Questions? Check:** `PI_SETUP_GUIDE.md`

**Happy coding on Pi! 🎉**

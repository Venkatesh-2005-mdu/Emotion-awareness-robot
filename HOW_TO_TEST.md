# How to Check Face Detection & Emotion Classification

## Quick Test (Recommended First)

Open PowerShell and run:
```powershell
& C:\Zenith_rovote\venv\Scripts\Activate.ps1
cd C:\Zenith_rovote
python test_realtime.py
```

This will:
- ✓ Open your camera
- ✓ Detect faces in real-time
- ✓ Classify emotions (Angry, Happy, Sad, etc.)
- Display results on screen

**What to look for:**
- Green boxes around your face = Face detected ✓
- Emotion label + confidence = Emotion classified ✓
- Console shows "Emotion: Happy (85% confidence)" etc.

Press 'Q' to quit the test.

---

## Full Web Interface Test

If the camera test works, run the Flask server:

```powershell
& C:\Zenith_rovote\venv\Scripts\Activate.ps1
cd C:\Zenith_rovote
python run.py
```

Then:
1. Open browser: http://localhost:5000
2. Click "Start Camera"
3. Allow microphone permissions when prompted
4. You should see:
   - ✓ Live video feed
   - ✓ Face detection boxes and labels
   - ✓ Emotion classification bars
   - ✓ Real-time transcription

---

## Troubleshooting

### Face not detected?
- Make sure your face is clearly visible
- Good lighting helps (avoid backlighting)
- Try getting closer to the camera
- The detector uses OpenCV Haar Cascade (built-in, very reliable)

### Emotion showing "Unknown"?
- Model may still be loading (wait 30 seconds first)
- Try clicking "Stop Camera" then "Start Camera" again
- Check browser console (F12) for errors

### Camera won't open?
- Check if another app is using the camera
- Restart your browser
- On Windows, go to Settings → Privacy → Camera and check permissions

### Audio not recording?
- Check microphone permissions:
  - Chrome/Edge: Settings → Privacy → Site settings → Microphone
  - Allow localhost:5000
- Check Windows Settings → Sound → Input devices
- Make sure microphone is not muted

---

## How It Works

1. **Face Detection**: Uses OpenCV Haar Cascade (instant, no ML required)
   - Draws green box around detected faces
   - ~95% accurate for front-facing faces

2. **Emotion Classification**: Uses custom CNN trained on 7 emotions
   - Analyzes facial features in each detected face
   - Returns confidence score (0-100%)
   - 7 emotions: Angry, Disgust, Fear, Happy, Neutral, Sad, Surprise

3. **Speech-to-Text**: Uses OpenAI Whisper
   - Records audio when you click "Record Audio"
   - Transcribes to text
   - Shows in "Transcription" tab

4. **AI Response**: Uses OpenAI GPT-3.5 Turbo
   - Generates responses based on emotion + text
   - Requires OPENAI_API_KEY in .env file

---

## Files You Need to Know About

- `python run.py` - Starts Flask server
- `python test_realtime.py` - Quick camera test
- `python diagnostic_test.py` - Full diagnostics
- `backend/app.py` - Main Flask app
- `backend/face_detector.py` - Face detection (uses OpenCV)
- `backend/emotion_detector.py` - Emotion classification (uses TensorFlow)
- `frontend/index.html` - Web interface
- `models/emotion_model.keras` - Emotion detection model (fresh)

---

## If Everything Passes Diagnostic

**You're all set!** The emotion awareness bot is ready to use:

✓ Face detection: Working (OpenCV Haar Cascade)
✓ Emotion classification: Working (TensorFlow CNN)
✓ Speech-to-text: Working (Whisper)
✓ Web UI: Working (Flask + HTML5)

Run `python run.py` and enjoy!

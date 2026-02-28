# 🤖 Emotion Awareness Bot

A sophisticated emotion-aware AI system that detects facial emotions, transcribes speech, generates contextual AI responses, and provides text-to-speech output. Built for Raspberry Pi with cloud-based processing and local audio synthesis.

## 📋 Project Overview

This project creates an intelligent bot that:
- 📹 **Face Detection**: Detects faces in video stream using OpenCV Haar Cascade
- 😊 **Emotion Classification**: Analyzes facial expressions for emotion detection using TensorFlow Lite or Keras
- 🎤 **Speech Recognition**: Converts audio to text using OpenAI's Whisper model
- 🤖 **AI Response Generation**: Generates contextual responses using OpenAI API
- 🔊 **Text-to-Speech**: Converts responses to natural speech using pyttsx3
- 💾 **Local Processing**: Audio synthesis and preliminary processing on device
- ☁️ **Cloud Processing**: Whisper and OpenAI processing for accuracy
- 📊 **Web UI**: Real-time interface for monitoring and interaction

## 🗂️ Project Structure

```
Zenith_rovote/
├── backend/
│   ├── __init__.py
│   ├── app.py                      # Flask main application
│   ├── face_detector.py            # Face detection using MediaPipe
│   ├── emotion_detector.py         # Emotion classification with TensorFlow
│   ├── speech_processor.py         # Audio processing & TTS
│   └── openai_integration.py       # OpenAI API integration
├── frontend/
│   └── index.html                  # Web UI (HTML/CSS/JS)
├── models/
│   ├── emotion_model.h5            # Pre-trained emotion model (download)
│   └── [other models]
├── pi_scripts/
│   ├── oled_display.py             # OLED display control
│   ├── arduino_serial.py           # Arduino communication
│   └── pi_main.py                  # Main Raspberry Pi script
├── config/
│   └── settings.py                 # Configuration file
├── setup.py                        # Setup & model downloader
├── requirements.txt                # Python dependencies
├── .env                           # Environment variables (create after setup)
└── README.md                       # This file
```

## 🔧 Installation & Setup

### Prerequisites
- **Windows/Linux Machine** for development
- **Python 3.8+**
- **OpenAI API Key** (get from https://platform.openai.com/api-keys)
- **Webcam & Microphone** (for testing)
- **Internet Connection** (for cloud processing)

### Step 1: Clone/Setup Project
```bash
cd C:\Zenith_rovote
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Download Dependencies and Models
```bash
python setup.py
```

This will:
- ✓ Create required directories
- ✓ Install all Python packages from requirements.txt
- ✓ Download Whisper model
- ✓ Download Emotion detection model
- ✓ Create .env template

### Step 4: Configure API Keys
Edit the `.env` file:
```bash
# .env
OPENAI_API_KEY=sk-your-api-key-here
WHISPER_MODEL=base
```

## 🚀 Usage

### Windows Development Mode

#### Start Backend Server
```bash
# From project root
cd backend
python app.py
```

The server starts at `http://localhost:5000`

#### Open Web UI
Open your browser and navigate to:
```
http://localhost:5000
```

### Quick Desktop Test (Emotion Demo)

For quick testing without the web UI, use the standalone emotion detection script:

```bash
python emotion_demo.py
```

This supports both modern TFLite and legacy Keras models. See [EMOTION_DEMO_GUIDE.md](EMOTION_DEMO_GUIDE.md) for full details.

**Usage:**
```bash
python emotion_demo.py --model models/emotion_model.tflite
python emotion_demo.py --model backend/models/emotion_model_mobilenet.h5  # legacy model
```
Press 'q' to quit.

### Web UI Controls

#### 📹 Video Stream & Face Detection
1. Click **"Start Camera"** - Opens webcam
2. The system displays:
   - Live video feed with face bounding boxes
   - Number of detected faces
   - Emotion detection (Angry, Disgust, Fear, Happy, Neutral, Sad, Surprise)
   - Confidence scores for each emotion

#### 🎤 Audio & Speech Processing
1. Click **"Start Recording"** - Records audio
2. Click **"Stop Recording"** - Stops and transcribes
3. Transcribed text appears in "📝 Transcription" tab
4. Click **"Generate AI Response"** - Creates emotion-aware response
5. Click **"Convert to Speech"** - Generates audio output

## 📦 Required Dependencies & Libraries

### Core Libraries
- **opencv-python** - Video processing
- **numpy** - Numerical computing
- **tensorflow/keras** - Deep learning
- **torch** - Alternative DL framework

### Face Detection & Emotion
- **mediapipe** - Face detection
- **cvzone** - OpenCV utilities
- **fer** - Facial emotion recognition
- **scikit-learn** - ML utilities

### Speech Processing
- **openai-whisper** - Speech-to-text (cloud)
- **pyttsx3** - Text-to-speech (local)
- **librosa** - Audio analysis
- **soundfile** - Audio file handling
- **pyaudio** - Audio device access

### Web Framework
- **flask** - Web server
- **flask-cors** - Cross-origin support
- **fastapi** - Alternative API framework
- **uvicorn** - ASGI server

### AI/APIs
- **openai** - OpenAI API client
- **python-dotenv** - Environment variables

### Raspberry Pi Support
- **Adafruit-SSD1306** - OLED display
- **pyserial** - Serial communication
- **RPi.GPIO** - GPIO control (Pi only)
- **board, busio** - I2C/SPI (Pi only)

## 🎓 How It Works

### Processing Pipeline

```
1. VIDEO STREAM
   └─> Face Detection (MediaPipe)
       └─> Face Extraction
           └─> Emotion Detection (TensorFlow)
               └─> Classification & Confidence

2. AUDIO STREAM  
   └─> Recording (PyAudio)
       └─> Transcription (Whisper API)
           └─> Text Output

3. AI RESPONSE GENERATION
   ├─> Transcribed Text
   ├─> Detected Emotion + Confidence
   └─> OpenAI API (GPT-3.5)
       └─> Contextual Response

4. TEXT-TO-SPEECH
   └─> pyttsx3 (Local Processing)
       └─> Audio Output
           └─> Speaker/Headphones
```

### Emotion Classes
- 😠 **Angry** - Red (0, 0, 255)
- 🤢 **Disgust** - Orange (0, 165, 255)
- 😨 **Fear** - Purple (128, 0, 128)
- 😊 **Happy** - Green (0, 255, 0)
- 😐 **Neutral** - Gray (128, 128, 128)
- 😢 **Sad** - Blue (255, 0, 0)
- 😲 **Surprise** - Yellow (0, 255, 255)

## 🎛️ Configuration

### Environment Variables (.env)
```ini
# API Configuration
OPENAI_API_KEY=your_key_here
WHISPER_MODEL=base|small|medium|large

# Flask
FLASK_ENV=development|production
FLASK_DEBUG=True|False

# Server
HOST=0.0.0.0
PORT=5000

# Audio
SAMPLE_RATE=16000
CHUNK_SIZE=1024

# Models
EMOTION_MODEL_PATH=models/emotion_model.h5
FACE_DETECTION_CONFIDENCE=0.5
```

## 🏠 Raspberry Pi Deployment

### Transfer to Pi

1. **Install OS**: Raspberry Pi OS (32-bit or 64-bit)

2. **Transfer Project**
```bash
scp -r Zenith_rovote pi@raspberry_pi_ip:/home/pi/
```

3. **Setup on Pi**
```bash
ssh pi@raspberry_pi_ip
cd Zenith_rovote
python setup.py
```

4. **Hardware Connections**
```
OLED Display (I2C):
- VCC -> Pi 3.3V
- GND -> Pi GND
- SDA -> GPIO 2 (BCM)
- SCL -> GPIO 3 (BCM)

USB Microphone/Webcam:
- Connect to any USB port

Speaker/Headphones:
- Connect to 3.5mm audio jack

Arduino (Optional):
- TX -> Pi RX (GPIO 15)
- RX -> Pi TX (GPIO 14)
- GND -> Pi GND
```

### Run on Pi
```bash
python pi_scripts/pi_main.py
```

## 🛠️ API Endpoints

### GET `/api/status`
Get current system status
```json
{
  "current_emotion": "Happy",
  "current_confidence": 0.95,
  "transcribed_text": "Hello, how are you?",
  "ai_response": "I'm doing great, thank you for asking!"
}
```

### POST `/api/process-frame`
Process video frame (base64 image)
```json
{
  "image": "data:image/jpeg;base64,..."
}
```

### POST `/api/transcribe-audio`
Transcribe audio file
```
Form Data:
- audio: [audio file]
```

### POST `/api/generate-response`
Generate AI response
```json
{
  "text": "User transcribed text",
  "emotion": "Happy",
  "emotion_probabilities": {...}
}
```

### POST `/api/text-to-speech`
Convert text to speech
```json
{
  "text": "Output text to speak"
}
```

## 📝 Example Code Usage

### Using Face Detector
```python
from backend.face_detector import FaceDetectionEngine
import cv2

detector = FaceDetectionEngine()
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    frame, bboxes, face_count = detector.detect_faces(frame)
    cv2.imshow('Faces', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
```

### Using Emotion Detector
```python
from backend.emotion_detector import EmotionDetector

detector = EmotionDetector('models/emotion_model.h5')
emotion, confidence, probs = detector.detect_emotion(face_roi)
print(f"Emotion: {emotion}, Confidence: {confidence:.2f}")
```

### Using Speech Processing
```python
from backend.speech_processor import SpeechProcessor

processor = SpeechProcessor()
processor.initialize_whisper('base')

# Transcribe
text, result = processor.transcribe_audio('audio.wav')

# TTS
processor.text_to_speech("Hello world!", "output.mp3")
```

## 🐛 Troubleshooting

### Camera Not Detected
```bash
# Windows: Check Device Manager
# Linux: ls -la /dev/video*
# Pi: raspi-config -> Camera -> Enable
```

### Microphone Issues
```bash
# Install audio tools
pip install soundcard
# Test recording
python -c "import pyaudio; pyaudio.PyAudio()"
```

### Whisper Model Download Issues
```bash
# Manual download
python -c "import whisper; whisper.load_model('base')"
# Or download from GitHub
```

### OpenAI API Errors
```bash
# Check API key
echo $OPENAI_API_KEY  # Linux/Mac
echo %OPENAI_API_KEY%  # Windows

# Test connection
python -c "import openai; print(openai.__version__)"
```

## 📚 Additional Resources

- **Whisper**: https://github.com/openai/whisper
- **MediaPipe**: https://mediapipe.dev/
- **TensorFlow**: https://www.tensorflow.org/
- **OpenAI**: https://platform.openai.com/
- **Flask**: https://flask.palletsprojects.com/
- **pyttsx3**: https://pyttsx3.readthedocs.io/

## 🔐 Security Notes

- Never commit `.env` file with real API keys
- Use environment variables for sensitive data
- Validate all user inputs
- Use HTTPS in production
- Implement rate limiting on APIs

## 📄 License

This project is for educational purposes.

## 👨‍💼 Support

For issues, questions, or contributions:
1. Check the troubleshooting section
2. Review API documentation in code
3. Check logs in `logs/` directory

---

**Happy Emotion Detecting! 🎉**

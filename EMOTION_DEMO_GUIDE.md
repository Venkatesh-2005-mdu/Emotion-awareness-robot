# Emotion Detection Demo Script

The `emotion_demo.py` script provides **realtime emotion detection from your webcam** with support for both modern TensorFlow Lite models and legacy Keras models.

## Features

- **Auto-detects model type** (.tflite → TensorFlow Lite, .h5/.keras → Keras)
- **Flexible preprocessing** for different model architectures
- **OpenCV Haar Cascade** face detection (fast, CPU-based)
- **Live video overlay** with emotion label and confidence score
- **Simple command-line interface** with camera index and model path selection

## Supported Models

### TensorFlow Lite Models (Recommended)
- Modern, optimized for edge devices
- Example: `models/emotion_model.tflite` (MobileNetV2 backbone)
- Expected input: 224×224 RGB images
- Output: 7 emotion classes (Angry, Disgust, Fear, Happy, Neutral, Sad, Surprise)

### Legacy Keras Models
- Older .h5 format models
- Example: `backend/models/emotion_model_mobilenet.h5`
- Expected input: 48×48 grayscale images
- Output: 6 emotion classes (Angry, Fear, Happy, Neutral, Sad, Surprise)

## Quick Start

### 1. Activate Virtual Environment
```powershell
cd C:\Zenith_rovote
& .\venv\Scripts\Activate.ps1
```

### 2. Run with Default TFLite Model
```powershell
python emotion_demo.py
```
- Uses `models/emotion_model.tflite` by default
- Opens default webcam (index 0)
- Press 'q' to quit

### 3. Run with Custom Model
```powershell
# Use a Keras .h5 model
python emotion_demo.py --model backend/models/emotion_model_mobilenet.h5

# Use a specific camera
python emotion_demo.py --src 1

# Both options together
python emotion_demo.py --model models/emotion_model.keras --src 1
```

## Usage Examples

```bash
# TFLite model (7 emotions)
python emotion_demo.py

# Legacy Keras grayscale model (6 emotions)
python emotion_demo.py --model path/to/your/model.h5

# If you have an external USB camera
python emotion_demo.py --src 1

# Specify both model and camera
python emotion_demo.py --model backend/models/emotion_model.h5 --src 1
```

## What You'll See

- **Green rectangle** around detected faces
- **Green label box** with emotion name and confidence percentage
- Example: `Happy: 87.3%`

Press 'q' at any time to quit the demo.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Camera not opening | Try `--src 1` or `--src 2` to use a different camera |
| Model not found | Ensure model file path is correct (relative to project root) |
| "No Face Found" | Ensure face is clearly visible and well-lit |
| Slow predictions | Using .h5 may be slower; try .tflite for better performance |

## How Models Are Selected

The script automatically determines which model to use:
- **Filename ends with `.tflite`** → Uses TensorFlow Lite (fast, 7 emotions)
- **Filename ends with `.h5` or `.keras`** → Uses Keras (slower, 6 emotions for legacy)

No additional configuration needed!

## Integration with Your Project

To use emotion classification in your Flask app or other code, import from `emotion_detector_tflite.py`:

```python
from emotion_detector_tflite import EmotionDetector

detector = EmotionDetector('models/emotion_model.tflite')
emotion, confidence, probs = detector.detect(face_image)
```

Or for legacy Keras models, use `emotion_detector.py`:

```python
from emotion_detector import EmotionDetector

detector = EmotionDetector('backend/models/emotion_model.h5')
emotion, confidence, probs = detector.detect(face_image)
```

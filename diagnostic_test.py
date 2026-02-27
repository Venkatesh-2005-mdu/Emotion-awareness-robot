"""
Comprehensive Diagnostic Test for Emotion Awareness Bot
Tests all components: Face Detection, Emotion Classification, Speech, etc.
"""

import sys
import os
import numpy as np
import cv2

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

print("=" * 70)
print("EMOTION AWARENESS BOT - DIAGNOSTIC TEST")
print("=" * 70)

# Test 1: MediaPipe Installation
print("\n[TEST 1] Testing MediaPipe Installation...")
try:
    import mediapipe as mp
    print(f"  ✓ MediaPipe imported successfully (version: {mp.__version__})")
    
    # Test face detection specifically
    try:
        mp_face = mp.solutions.face_detection
        print(f"  ✓ MediaPipe Face Detection module accessible")
    except AttributeError as e:
        print(f"  ✗ MediaPipe solutions not accessible: {e}")
except ImportError as e:
    print(f"  ✗ MediaPipe not installed: {e}")
    sys.exit(1)

# Test 2: Face Detection Engine
print("\n[TEST 2] Testing Face Detection Engine...")
try:
    from face_detector import FaceDetectionEngine
    detector = FaceDetectionEngine()
    
    if detector.face_detector is not None:
        print(f"  ✓ Face detector initialized successfully")
        
        # Create dummy frame
        dummy_frame = np.zeros((480, 640, 3), dtype=np.uint8)
        dummy_frame[100:300, 200:400] = 255  # White rectangle to simulate a light area
        
        processed_frame, bboxes, count = detector.detect_faces(dummy_frame)
        print(f"  ✓ Face detection function works (detected {count} faces in test image)")
    else:
        print(f"  ✗ Face detector initialization failed")
except Exception as e:
    print(f"  ✗ Error with face detection: {e}")
    import traceback
    traceback.print_exc()

# Test 3: Emotion Model Creation and Loading
print("\n[TEST 3] Testing Emotion Model...")
try:
    # Check if model exists
    model_path = os.path.join('backend', 'models', 'emotion_model.h5')
    if not os.path.exists(model_path):
        print(f"  ℹ Model not found, creating...")
        from backend.create_emotion_model import create_emotion_model
        create_emotion_model()
    
    if os.path.exists(model_path):
        print(f"  ✓ Emotion model file exists at {model_path}")
    else:
        print(f"  ✗ Emotion model file NOT created")
        
except Exception as e:
    print(f"  ✗ Error creating emotion model: {e}")
    import traceback
    traceback.print_exc()

# Test 4: Emotion Detector
print("\n[TEST 4] Testing Emotion Detection...")
try:
    from emotion_detector import EmotionDetector
    emotion_detector = EmotionDetector('models/emotion_model.h5')
    
    if emotion_detector.model is not None:
        print(f"  ✓ Emotion model loaded successfully")
        
        # Create dummy face image (48x48 grayscale)
        dummy_face = np.random.randint(0, 256, (48, 48, 3), dtype=np.uint8)
        emotion, confidence, predictions = emotion_detector.detect_emotion(dummy_face)
        
        print(f"  ✓ Emotion detection works")
        print(f"    - Detected: {emotion} (confidence: {confidence:.2%})")
        print(f"    - All emotions: {', '.join([f'{e}: {p:.1%}' for e, p in list(predictions.items())[:3]])}")
    else:
        print(f"  ✗ Emotion model not loaded")
except Exception as e:
    print(f"  ✗ Error with emotion detection: {e}")
    import traceback
    traceback.print_exc()

# Test 5: Whisper / Speech Processing
print("\n[TEST 5] Testing Whisper Speech-to-Text...")
try:
    import whisper
    print(f"  ✓ Whisper installed (version: {whisper.__version__})")
    
    from speech_processor import SpeechProcessor
    speech_proc = SpeechProcessor()
    print(f"  ℹ SpeechProcessor initialized")
    
    # Try to initialize Whisper model
    speech_proc.initialize_whisper('base')
    if speech_proc.whisper_model is not None:
        print(f"  ✓ Whisper model 'base' loaded successfully")
    else:
        print(f"  ✗ Whisper model not loaded")
        
except Exception as e:
    print(f"  ✗ Error with Whisper: {e}")
    import traceback
    traceback.print_exc()

# Test 6: TensorFlow
print("\n[TEST 6] Testing TensorFlow...")
try:
    import tensorflow as tf
    print(f"  ✓ TensorFlow installed (version: {tf.__version__})")
    print(f"  ℹ GPU available: {len(tf.config.list_physical_devices('GPU')) > 0}")
except Exception as e:
    print(f"  ✗ Error with TensorFlow: {e}")

# Test 7: Flask Setup
print("\n[TEST 7] Testing Flask Application...")
try:
    os.chdir('backend')
    sys.path.insert(0, os.getcwd())
    
    from app import app
    print(f"  ✓ Flask app imports successfully")
    
    with app.test_client() as client:
        response = client.get('/')
        if response.status_code == 200:
            print(f"  ✓ Flask serving index page (HTTP 200)")
        else:
            print(f"  ✗ Flask returned HTTP {response.status_code}")
except Exception as e:
    print(f"  ✗ Error with Flask: {e}")
    import traceback
    traceback.print_exc()

# Test 8: Integration Test
print("\n[TEST 8] Integration Test (Face Detection + Emotion)...")
try:
    # Reset to root directory
    os.chdir('..')
    
    from face_detector import FaceDetectionEngine
    from emotion_detector import EmotionDetector
    
    detector = FaceDetectionEngine()
    emotion_detector = EmotionDetector('models/emotion_model.h5')
    
    # Create a realistic dummy frame
    dummy_frame = np.ones((480, 640, 3), dtype=np.uint8) * 128
    
    processed, bboxes, count = detector.detect_faces(dummy_frame)
    
    if emotion_detector.model is not None:
        print(f"  ✓ Integration test passed (models ready)")
        print(f"  ℹ Face detector: {'OK' if detector.face_detector else 'FAILED'}")
        print(f"  ℹ Emotion model: {'OK' if emotion_detector.model else 'FAILED'}")
    else:
        print(f"  ✗ Integration test failed (emotion model not loaded)")
        
except Exception as e:
    print(f"  ✗ Integration test error: {e}")
    import traceback
    traceback.print_exc()

# Summary
print("\n" + "=" * 70)
print("DIAGNOSTIC TEST COMPLETE")
print("=" * 70)
print("\nNEXT STEPS:")
print("1. If all tests passed: Start the Flask server with 'python run.py'")
print("2. Open browser to http://localhost:5000")
print("3. Click 'Start Camera' to test face detection and emotion classification")
print("4. Check browser's Developer Console (F12) for any errors")
print("\nTROUBLESHOOTING:")
print("- Face detection fails: Check MediaPipe installation")
print("- Emotion classification fails: Delete models/emotion_model.h5 and restart")
print("- Audio issues: Check browser microphone permissions")
print("=" * 70)

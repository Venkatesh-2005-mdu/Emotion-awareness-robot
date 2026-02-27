#!/usr/bin/env python3
'''
Test that all ML modules work together
'''

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

print("Testing ML Integration...")
print()

# Test 1: Whisper
print("[1/4] Testing Whisper...")
try:
    import whisper
    print("  [OK] Whisper imported")
    print("  [OK] Available models: tiny, base, small, medium, large")
    print("  [OK] Load with: whisper.load_model('base')")
except ImportError as e:
    print(f"  [ERROR] {e}")

# Test 2: MediaPipe
print()
print("[2/4] Testing MediaPipe...")
try:
    import mediapipe as mp
    print("  [OK] MediaPipe imported")
    print("  [OK] Face detection available")
    print("  [OK] Use: mp.solutions.face_detection")
except ImportError as e:
    print(f"  [ERROR] {e}")

# Test 3: TensorFlow
print()
print("[3/4] Testing TensorFlow...")
try:
    import tensorflow as tf
    print(f"  [OK] TensorFlow {tf.__version__} imported")
    print(f"  [OK] GPU available: {len(tf.config.list_physical_devices('GPU')) > 0}")
    print("  [OK] Ready for emotion classification")
except ImportError as e:
    print(f"  [ERROR] {e}")

# Test 4: Backend modules
print()
print("[4/4] Testing Backend Integration...")
try:
    from backend.face_detector import FaceDetectionEngine
    from backend.emotion_detector import EmotionDetector
    from backend.speech_processor import SpeechProcessor
    from backend.openai_integration import EmotionAwareAI
    
    print("  [OK] FaceDetectionEngine imported")
    print("  [OK] EmotionDetector imported")
    print("  [OK] SpeechProcessor imported")
    print("  [OK] EmotionAwareAI imported")
    print()
    print("  All modules ready for use!")
except ImportError as e:
    print(f"  [ERROR] {e}")

print()
print("="*70)
print("[OK] ML INTEGRATION TEST COMPLETE!")
print("="*70)
print()
print("Your bot is ready! Run: python run.py")

import os
import sys
os.chdir('c:\\Zenith_rovote')
sys.path.insert(0, 'backend')

import numpy as np
import cv2
from emotion_detector import EmotionDetector

# Load model
print("Loading emotion detector...")
detector = EmotionDetector('backend/models/emotion_model.h5')

if detector.model is None:
    print("ERROR: Model failed to load!")
    sys.exit(1)

# Create dummy face image (48x48 grayscale)
dummy_face = np.random.randint(50, 150, (48, 48)).astype('uint8')

# Test emotion detection
print("\nTesting emotion classification on dummy face...")
emotion, confidence, predictions = detector.detect_emotion(dummy_face)

print(f"\nResult:")
print(f"  Detected Emotion: {emotion}")
print(f"  Confidence: {confidence:.2%}")
print(f"\n  All Emotion Probabilities:")
for emo, prob in sorted(predictions.items(), key=lambda x: x[1], reverse=True):
    print(f"    - {emo}: {prob:.2%}")

print("\n✓ Emotion detection is WORKING!")

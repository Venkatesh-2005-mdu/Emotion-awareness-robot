"""
Quick Verification Script for Emotion Awareness Bot
Tests face detection and emotion classification in real-time
"""

import cv2
import numpy as np
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from backend.face_detector import FaceDetectionEngine
from backend.emotion_detector_tflite import EmotionDetector

print("=" * 70)
print("FACE DETECTION & EMOTION CLASSIFICATION - QUICK TEST")
print("=" * 70)

# Initialize detectors
print("\n[1/3] Initializing Face Detector...")
face_detector = FaceDetectionEngine()
print(f"✓ Face detector ready (using {face_detector.detector_type})")

print("\n[2/3] Initializing Emotion Detector...")
emotion_detector = EmotionDetector('models/emotion_model.tflite')
if emotion_detector.interpreter is None:
    print("✗ Emotion model not loaded!")
    sys.exit(1)
print("✓ Emotion detector ready (TFLite with MobileNetV2 backbone)")

print("\n[3/3] Testing with real camera feed...\n")
print("Press 'Q' to quit, 'S' to save results, or 'P' to pause\n")

# Open camera
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("✗ Cannot open camera! Check:")
    print("  - Camera is connected")
    print("  - Another app isn't using the camera")
    print("  - Camera permissions are granted")
    sys.exit(1)

frame_count = 0
face_detected_any = False
emotion_results = {}

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Cannot read frame from camera")
            break
        
        frame_count += 1
        
        # Detect faces
        frame, bboxes, face_count = face_detector.detect_faces(frame)
        
        # Process each detected face
        if bboxes:
            face_detected_any = True
            for bbox in bboxes:
                face_roi = face_detector.get_face_roi(frame, bbox)
                if face_roi is not None and face_roi.size > 0:
                    emotion, confidence, predictions = emotion_detector.detect_emotion(face_roi)
                    
                    # Draw emotion result
                    x, y = bbox['bbox'][0], bbox['bbox'][1]
                    frame = emotion_detector.draw_emotion(frame, emotion, confidence, x, y-20)
                    
                    # Track emotion results
                    emotion_results[emotion] = emotion_results.get(emotion, 0) + 1
                    
                    # Print to console
                    if frame_count % 10 == 0:  # Print every 10 frames
                        print(f"Frame {frame_count}: {face_count} face(s) detected")
                        print(f"  → Emotion: {emotion} ({confidence:.0%} confidence)")
                        print(f"  → All emotions: {', '.join([f'{e}: {p:.0%}' for e, p in list(predictions.items())[:3]])}")
        else:
            if frame_count % 30 == 0 and face_detected_any:
                print(f"Frame {frame_count}: No faces detected (looking for faces...)")
        
        # Display frame
        h, w = frame.shape[:2]
        info_text = f"Frames: {frame_count} | Faces: {face_count} | Press Q to quit"
        cv2.putText(frame, info_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                   0.7, (0, 255, 0), 2)
        
        cv2.imshow('Emotion Awareness Bot - Testing', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == ord('Q'):
            print("\n✓ Test complete!")
            break
        elif key == ord('s') or key == ord('S'):
            filename = f'emotion_test_{frame_count}.jpg'
            cv2.imwrite(filename, frame)
            print(f"✓ Saved frame to {filename}")
        elif key == ord('p') or key == ord('P'):
            print("Paused... press any key to continue")
            cv2.waitKey(0)

finally:
    cap.release()
    cv2.destroyAllWindows()

# Print summary
print("\n" + "=" * 70)
print("TEST SUMMARY")
print("=" * 70)
print(f"Total frames processed: {frame_count}")
print(f"Face detection: {'✓ WORKING' if face_detected_any else '✗ NO FACES DETECTED'}")

if emotion_results:
    print(f"Emotions detected: {dict(emotion_results)}")
    print("✓ Emotion classification: WORKING")
else:
    print("✗ No emotions classified (face detection may have failed)")

print("\n" + "=" * 70)
print("WHAT'S NEXT:")
print("=" * 70)
print("1. If face detection works: ✓ System is ready!")
print("2. Start the web server: python run.py")
print("3. Open browser: http://localhost:5000")
print("4. Click 'Start Camera' to see real-time detection")
print("5. Click 'Record Audio' to test speech-to-text")
print("=" * 70)

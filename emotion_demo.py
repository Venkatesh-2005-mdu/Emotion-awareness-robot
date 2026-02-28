#!/usr/bin/env python3
"""
Realtime Emotion Detector using DeepFace (accurate, pre-trained model).
DeepFace uses VGGFace trained on FER2013 dataset for emotion classification.
Supports: Angry, Disgust, Fear, Happy, Neutral, Sad, Surprise
"""

import argparse
import sys
import cv2
import numpy as np
from deepface import DeepFace

EMOTION_COLORS = {
    'Angry': (0, 0, 255),      # Red
    'Disgust': (0, 128, 0),    # Dark Green
    'Fear': (128, 0, 128),     # Purple
    'Happy': (0, 255, 0),      # Green
    'Neutral': (128, 128, 128), # Gray
    'Sad': (0, 165, 255),      # Orange
    'Surprise': (255, 255, 0)  # Cyan
}


def text_on_detected_boxes(text, text_x, text_y, image, font_scale=0.7,
                           font=cv2.FONT_HERSHEY_SIMPLEX,
                           font_color=(255, 255, 255),
                           font_thickness=1,
                           rectangle_bgr=(0, 128, 0)):
    """Overlay text with background rectangle on image."""
    (text_width, text_height), baseline = cv2.getTextSize(
        text, font, fontScale=font_scale, thickness=font_thickness
    )
    box_coords = (
        (text_x - 5, text_y + 5),
        (text_x + text_width + 5, text_y - text_height - 5)
    )
    cv2.rectangle(image, box_coords[0], box_coords[1], rectangle_bgr, cv2.FILLED)
    cv2.putText(
        image, text, (text_x, text_y), font, font_scale,
        font_color, font_thickness, cv2.LINE_AA
    )


def process_frame(frame, face_cascade):
    """Detect faces and emotions in frame using DeepFace."""
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)
    
    if len(faces) == 0:
        cv2.putText(frame, "No faces detected", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        return frame
    
    for (x, y, w, h) in faces:
        # Draw face rectangle
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # Extract and prepare face region
        face_roi = frame[y:y + h, x:x + w].copy()
        
        try:
            # Analyze emotion using DeepFace
            result = DeepFace.analyze(
                img_path=face_roi,
                actions=['emotion'],
                silent=True,
                enforce_detection=False
            )
            
            if result and len(result) > 0 and 'emotion' in result[0]:
                emotions = result[0]['emotion']
                
                # Get top emotion
                top_emotion = max(emotions, key=emotions.get)
                confidence = emotions[top_emotion]
                
                # Create label with color
                label_text = f"{top_emotion}: {confidence*100:.1f}%"
                color = EMOTION_COLORS.get(top_emotion, (0, 255, 0))
                
                # Position label above face
                label_y = y - 10 if y - 10 > 20 else y + h + 25
                text_on_detected_boxes(
                    label_text, x + 5, label_y, frame,
                    font_scale=0.8, rectangle_bgr=color, font_thickness=2
                )
        
        except Exception as e:
            # Show error on frame for debugging
            cv2.putText(frame, f"Error: {str(e)[:30]}", (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
    
    return frame


def run_camera(src=0):
    """Run realtime emotion detection from camera."""
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    
    cap = cv2.VideoCapture(src)
    if not cap.isOpened():
        print(f"✗ Cannot open camera {src}")
        return
    
    print(f"✓ Camera {src} opened. Using DeepFace pre-trained emotion model.")
    print("  Emotions: Angry, Disgust, Fear, Happy, Neutral, Sad, Surprise")
    print("  Press 'q' to quit. Smile/frown to see emotion detection!\n")
    
    frame_count = 0
    import time
    start_time = time.time()
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Resize frame for faster processing
        frame = cv2.resize(frame, (640, 480))
        
        # Process frame for emotion detection
        out = process_frame(frame, face_cascade)
        
        frame_count += 1
        
        # Show FPS every 30 frames
        if frame_count % 30 == 0:
            elapsed = time.time() - start_time
            fps = frame_count / elapsed
            print(f"[Frame {frame_count}] FPS: {fps:.1f} | Emotion detection active")
        
        # Add frame counter to corner
        cv2.putText(out, f"Frame: {frame_count}", (10, out.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        
        cv2.imshow('Emotion Detector (DeepFace - Accurate)', out)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    elapsed = time.time() - start_time
    fps = frame_count / elapsed if elapsed > 0 else 0
    print(f"\n✓ Closed after {frame_count} frames ({elapsed:.1f}s, {fps:.1f} FPS)")


def main():
    parser = argparse.ArgumentParser(
        description='Realtime emotion detection using DeepFace (accurate pre-trained model)'
    )
    parser.add_argument(
        '--src', '-s', default=0, type=int,
        help='Video source (camera index, default: 0)'
    )
    args = parser.parse_args()
    
    print("=" * 70)
    print("  DeepFace Emotion Detector - Pre-trained VGGFace (FER2013)")
    print("=" * 70)
    print("  Fast, accurate emotion classification")
    print("  Emotions: Angry, Disgust, Fear, Happy, Neutral, Sad, Surprise")
    print("=" * 70 + "\n")
    
    run_camera(src=args.src)


if __name__ == '__main__':
    main()

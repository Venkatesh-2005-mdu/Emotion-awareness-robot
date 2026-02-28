"""
DeepFace Emotion Detection Module
Uses pre-trained VGGFace model trained on FER2013 dataset for accurate emotion classification.
"""

import cv2
import numpy as np
from deepface import DeepFace


class EmotionDetector:
    """Emotion detection using DeepFace pre-trained model (accurate)."""
    
    EMOTIONS = ['Angry', 'Disgust', 'Fear', 'Happy', 'Neutral', 'Sad', 'Surprise']
    
    def __init__(self, model_path=None):
        """Initialize DeepFace emotion detector.
        
        Args:
            model_path: Ignored for DeepFace (uses built-in pre-trained model)
        """
        self.model = 'DeepFace'
        print("[OK] DeepFace emotion detector initialized (pre-trained on FER2013)")
    
    def detect_emotion(self, face_image):
        """Detect emotion from a face image.
        
        Args:
            face_image: BGR image (numpy array) containing a cropped face
            
        Returns:
            Tuple: (emotion_label, confidence, emotion_dict)
                - emotion_label: str (e.g., 'Happy')
                - confidence: float (0-1)
                - emotion_dict: dict with all emotion probabilities
        """
        try:
            # Ensure image is numpy array
            if not isinstance(face_image, np.ndarray):
                return 'Unknown', 0.0, {e: 0.0 for e in self.EMOTIONS}
            
            # Check image dimensions
            if face_image.size == 0 or len(face_image.shape) != 3:
                return 'Unknown', 0.0, {e: 0.0 for e in self.EMOTIONS}
            
            # Analyze emotion using DeepFace
            result = DeepFace.analyze(
                img_path=face_image,
                actions=['emotion'],
                silent=True,
                enforce_detection=False
            )
            
            if not result:
                return 'Unknown', 0.0, {e: 0.0 for e in self.EMOTIONS}
            
            # Extract emotion probabilities
            emotion_dict = result[0]['emotion']
            
            # Get top emotion
            top_emotion = max(emotion_dict, key=emotion_dict.get)
            confidence = emotion_dict.get(top_emotion, 0.0)
            
            # Normalize confidence to 0-1 range if needed
            if confidence > 1:
                confidence = confidence / 100.0
            
            return top_emotion, float(confidence), emotion_dict
        
        except Exception as e:
            # Fallback on error
            print(f"Error detecting emotion: {e}")
            return 'Unknown', 0.0, {e: 0.0 for e in self.EMOTIONS}
    
    def detect_emotion_batch(self, frame, bboxes):
        """Detect emotions for multiple faces in a frame.
        
        Args:
            frame: Full frame image (BGR)
            bboxes: List of bounding boxes [(x, y, w, h), ...]
            
        Returns:
            List of (emotion, confidence, bbox) tuples
        """
        results = []
        for (x, y, w, h) in bboxes:
            face_roi = frame[y:y + h, x:x + w]
            if face_roi.size > 0:
                emotion, confidence, _ = self.detect_emotion(face_roi)
                results.append((emotion, confidence, (x, y, w, h)))
        return results


if __name__ == '__main__':
    # Test the detector
    detector = EmotionDetector()
    
    # Load a test image (if available)
    test_image = cv2.imread('test_face.jpg')
    if test_image is not None:
        emotion, confidence, probs = detector.detect_emotion(test_image)
        print(f"Detected: {emotion} ({confidence*100:.1f}%)")
        print(f"All emotions: {probs}")
    else:
        print("No test image available")

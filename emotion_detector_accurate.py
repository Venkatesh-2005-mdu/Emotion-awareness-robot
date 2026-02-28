"""
Accurate emotion detection using deepface library.
Provides reliable emotion classification with 7 emotion classes.
"""

import cv2
import numpy as np
from deepface import DeepFace


class AccurateEmotionDetector:
    """Emotion detector using DeepFace pre-trained models"""
    
    def __init__(self, model_name='Emotion', enforce_detection=False):
        """
        Initialize emotion detector.
        
        Args:
            model_name: Model name (default 'Emotion' uses DeepFace's Emotion model)
            enforce_detection: If False, doesn't fail on parse errors
        """
        self.model_name = model_name
        self.enforce_detection = enforce_detection
        self.emotion_labels = ['Angry', 'Disgust', 'Fear', 'Happy', 'Neutral', 'Sad', 'Surprise']
    
    def detect(self, face_image_bgr):
        """
        Detect emotion from face image.
        
        Args:
            face_image_bgr: BGR image of face (cropped face region)
        
        Returns:
            tuple: (emotion_label, confidence, {emotion: probability})
        """
        try:
            # DeepFace expects BGR format
            result = DeepFace.analyze(face_image_bgr, actions=['emotion'], enforce_detection=self.enforce_detection)
            
            if isinstance(result, list):
                result = result[0]
            
            emotions = result.get('emotion', {})
            
            # Get dominant emotion and confidence
            if emotions:
                emotion_label = result.get('dominant_emotion', 'Neutral')
                confidence = emotions.get(emotion_label, 0) / 100.0  # Convert to 0-1 range
                
                # Ensure emotion is in our label list
                if emotion_label not in self.emotion_labels and len(self.emotion_labels) >= 6:
                    # Map to closest label
                    emotion_label = max(emotions.items(), key=lambda x: x[1])[0]
                
                return emotion_label, confidence, emotions
            else:
                return 'Neutral', 0.5, {e: 0 for e in self.emotion_labels}
                
        except Exception as e:
            print(f"Error detecting emotion: {e}")
            return 'Neutral', 0.5, {e: 0 for e in self.emotion_labels}

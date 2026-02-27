"""
Emotion Detection Module using TensorFlow
Classifies emotions from facial expressions
"""

import cv2
import numpy as np
import tensorflow as tf
from tensorflow import keras
import os


class EmotionDetector:
    def __init__(self, model_path='models/emotion_model.keras'):
        """
        Initialize emotion detector with pre-trained model
        Args:
            model_path: Path to the emotion detection model
        """
        self.emotions = ['Angry', 'Disgust', 'Fear', 'Happy', 'Neutral', 'Sad', 'Surprise']
        self.model_path = model_path
        self.model = None
        
        # Try multiple path formats
        paths_to_try = [
            model_path,
            model_path.replace('.keras', '.h5'),
            'models/emotion_model.keras',
            'models/emotion_model.h5'
        ]
        
        # Try to load model, if not available, create one
        for path in paths_to_try:
            if os.path.exists(path):
                try:
                    print(f"Loading emotion model from {path}...")
                    self.model = keras.models.load_model(path)
                    print(f"✓ Emotion model loaded successfully from {path}")
                    return
                except (ValueError, AttributeError) as e:
                    if "Lambda" in str(e):
                        print(f"Detected Lambda layer issue in {path}, trying unsafe deserialization...")
                        try:
                            keras.config.enable_unsafe_deserialization()
                            self.model = keras.models.load_model(path, safe_mode=False)
                            print(f"✓ Emotion model loaded with unsafe deserialization")
                            return
                        except Exception as e2:
                            print(f"Failed with unsafe deserialization: {e2}")
                            continue
                    else:
                        print(f"Error loading {path}: {e}")
                        continue
                except Exception as e:
                    print(f"Error loading {path}: {e}")
                    continue
        
        # If no model found, create one
        print(f"No existing model found")
        try:
            print(f"Creating new emotion model...")
            from create_emotion_model import create_emotion_model
            new_model_path = create_emotion_model(force_create=True)
            if new_model_path and os.path.exists(new_model_path):
                try:
                    self.model = keras.models.load_model(new_model_path)
                    print(f"✓ Emotion model created and loaded successfully")
                except Exception as e:
                    print(f"Error loading newly created model: {e}")
        except Exception as e:
            print(f"Could not create model: {e}")
    
    def detect_emotion(self, face_roi):
        """
        Detect emotion from face region
        Args:
            face_roi: Face region of interest (cropped face image)
        Returns:
            emotion: Detected emotion label
            confidence: Confidence score (0-1)
            emotion_predictions: All emotion probabilities
        """
        if self.model is None:
            return "Unknown", 0.0, {}
        
        try:
            # Preprocess face image
            processed_face = self._preprocess_face(face_roi)
            
            # Predict emotion
            predictions = self.model.predict(processed_face, verbose=0)
            emotion_idx = np.argmax(predictions[0])
            confidence = predictions[0][emotion_idx]
            emotion = self.emotions[emotion_idx]
            
            # Create emotion predictions dictionary
            emotion_predictions = {
                self.emotions[i]: float(predictions[0][i]) 
                for i in range(len(self.emotions))
            }
            
            return emotion, float(confidence), emotion_predictions
        
        except Exception as e:
            print(f"Error in emotion detection: {e}")
            return "Error", 0.0, {}
    
    def _preprocess_face(self, face_roi):
        """
        Preprocess face image for model input
        Args:
            face_roi: Raw face image
        Returns:
            processed: Preprocessed image for model
        """
        # Resize to 48x48 (standard for most emotion models)
        face_resized = cv2.resize(face_roi, (48, 48))
        
        # Convert to grayscale if color
        if len(face_resized.shape) == 3:
            face_resized = cv2.cvtColor(face_resized, cv2.COLOR_BGR2GRAY)
        
        # Normalize
        face_normalized = face_resized.astype('float32') / 255.0
        
        # Add batch dimension and channel dimension
        face_normalized = np.expand_dims(face_normalized, axis=0)
        face_normalized = np.expand_dims(face_normalized, axis=-1)
        
        return face_normalized
    
    def draw_emotion(self, frame, emotion, confidence, x, y):
        """
        Draw emotion label and confidence on frame
        Args:
            frame: Input frame
            emotion: Emotion label
            confidence: Confidence score
            x, y: Position to draw text
        Returns:
            frame: Frame with emotion drawn
        """
        text = f"{emotion}: {confidence:.2f}"
        color = self._get_emotion_color(emotion)
        
        cv2.putText(frame, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 
                   1.0, color, 2)
        
        return frame
    
    def _get_emotion_color(self, emotion):
        """Get color for emotion for visualization"""
        colors = {
            'Angry': (0, 0, 255),      # Red
            'Disgust': (0, 165, 255),  # Orange
            'Fear': (128, 0, 128),     # Purple
            'Happy': (0, 255, 0),      # Green
            'Neutral': (128, 128, 128), # Gray
            'Sad': (255, 0, 0),        # Blue
            'Surprise': (0, 255, 255)  # Yellow
        }
        return colors.get(emotion, (255, 255, 255))

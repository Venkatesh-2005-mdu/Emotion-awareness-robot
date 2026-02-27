"""
Emotion Detection Module using TensorFlow Lite
Classifies emotions from facial expressions
Uses pretrained TFLite model with MobileNetV2 backbone
"""

import cv2
import numpy as np
import os


class EmotionDetector:
    def __init__(self, model_path='models/emotion_model.tflite'):
        """
        Initialize emotion detector with TFLite model
        Args:
            model_path: Path to the .tflite model file
        """
        self.emotions = ['Angry', 'Disgust', 'Fear', 'Happy', 'Neutral', 'Sad', 'Surprise']
        self.model_path = model_path
        self.interpreter = None
        self.input_details = None
        self.output_details = None
        self.input_shape = None
        
        # Try to load TFLite model
        self._load_tflite_model()
    
    def _load_tflite_model(self):
        """Load and initialize TFLite interpreter"""
        try:
            import tensorflow as tf
            
            # Check if model exists
            if not os.path.exists(self.model_path):
                print(f"Model not found at {self.model_path}")
                print(f"Creating TFLite model...")
                self._create_tflite_model()
            
            if os.path.exists(self.model_path):
                print(f"Loading TFLite emotion model from {self.model_path}...")
                
                # Create interpreter
                self.interpreter = tf.lite.Interpreter(model_path=self.model_path)
                self.interpreter.allocate_tensors()
                
                # Get input and output details
                self.input_details = self.interpreter.get_input_details()
                self.output_details = self.interpreter.get_output_details()
                self.input_shape = self.input_details[0]['shape']
                
                print(f"✓ TFLite emotion model loaded successfully")
                print(f"  Input shape: {self.input_shape}")
                print(f"  Output shape: {self.output_details[0]['shape']}")
                print(f"  Emotions: {', '.join(self.emotions)}")
            else:
                print(f"✗ Failed to create TFLite model")
                
        except ImportError:
            print("Error: TensorFlow not installed")
        except Exception as e:
            print(f"Error loading TFLite model: {e}")
            import traceback
            traceback.print_exc()
    
    def _create_tflite_model(self):
        """Create TFLite model using setup script"""
        try:
            from setup_tflite_model import setup_tflite_emotion_model
            setup_tflite_emotion_model()
        except Exception as e:
            print(f"Error creating TFLite model: {e}")
    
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
        if self.interpreter is None:
            return "Unknown", 0.0, {}
        
        try:
            # Preprocess face image
            processed_face = self._preprocess_face(face_roi)
            
            # Run inference
            self.interpreter.set_tensor(self.input_details[0]['index'], processed_face)
            self.interpreter.invoke()
            
            # Get predictions
            output_data = self.interpreter.get_tensor(self.output_details[0]['index'])
            predictions = output_data[0]
            
            # Get emotion with highest probability
            emotion_idx = np.argmax(predictions)
            confidence = predictions[emotion_idx]
            emotion = self.emotions[emotion_idx]
            
            # Create emotion predictions dictionary
            emotion_predictions = {
                self.emotions[i]: float(predictions[i]) 
                for i in range(len(self.emotions))
            }
            
            return emotion, float(confidence), emotion_predictions
        
        except Exception as e:
            print(f"Error in emotion detection: {e}")
            return "Error", 0.0, {}
    
    def _preprocess_face(self, face_roi):
        """
        Preprocess face image for TFLite model
        The model expects 224x224 RGB input
        Args:
            face_roi: Raw face image (BGR)
        Returns:
            processed: Preprocessed image for model (float32, normalized)
        """
        # Resize to model input size (224x224)
        face_resized = cv2.resize(face_roi, (224, 224))
        
        # Convert BGR to RGB if needed
        if len(face_resized.shape) == 3 and face_resized.shape[2] == 3:
            face_resized = cv2.cvtColor(face_resized, cv2.COLOR_BGR2RGB)
        elif len(face_resized.shape) == 2:
            # If grayscale, convert to RGB by repeating channels
            face_resized = cv2.cvtColor(face_resized, cv2.COLOR_GRAY2RGB)
        
        # Normalize to [0, 1]
        face_normalized = face_resized.astype('float32') / 255.0
        
        # Add batch dimension if needed
        if len(face_normalized.shape) == 3:
            face_normalized = np.expand_dims(face_normalized, axis=0)
        
        return face_normalized.astype(np.float32)
    
    def draw_emotion(self, frame, emotion, confidence, x, y):
        """
        Draw emotion label and confidence on frame
        Args:
            frame: Input frame
            emotion: Emotion label
            confidence: Confidence score (0-1)
            x, y: Position to draw text
        Returns:
            frame: Frame with emotion drawn
        """
        text = f"{emotion}: {confidence:.0%}"
        color = self._get_emotion_color(emotion)
        
        # Draw background rectangle for text
        text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 1.0, 2)[0]
        cv2.rectangle(frame, (x, y - 25), (x + text_size[0], y + 10), (0, 0, 0), -1)
        
        # Draw text
        cv2.putText(frame, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 
                   1.0, color, 2)
        
        return frame
    
    def _get_emotion_color(self, emotion):
        """Get color for emotion for visualization"""
        color_map = {
            'Angry': (0, 0, 255),      # Red
            'Disgust': (0, 165, 255),  # Orange
            'Fear': (128, 0, 128),     # Purple
            'Happy': (0, 255, 0),      # Green
            'Neutral': (255, 255, 255),# White
            'Sad': (255, 0, 0),        # Blue
            'Surprise': (0, 255, 255)  # Yellow
        }
        return color_map.get(emotion, (255, 255, 255))

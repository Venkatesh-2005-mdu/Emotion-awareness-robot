"""
Face Detection Module using OpenCV Haar Cascade (with MediaPipe fallback)
Detects faces in video stream for emotion analysis
"""

import cv2
import numpy as np
import os


class FaceDetectionEngine:
    def __init__(self):
        """Initialize face detector - tries MediaPipe first, falls back to OpenCV Haar Cascade"""
        self.face_detector = None
        self.detector_type = None
        self.face_count = 0
        
        # Try MediaPipe first
        mp_success = self._init_mediapipe()
        
        # Fall back to OpenCV Haar Cascade if MediaPipe fails
        if not mp_success:
            self._init_opencv_cascade()
    
    def _init_mediapipe(self):
        """Try to initialize MediaPipe face detector"""
        try:
            import mediapipe
            
            # Check if solutions module is accessible
            if hasattr(mediapipe, 'solutions'):
                solutions = mediapipe.solutions
                self.mp_face_detection = solutions.face_detection
                self.face_detector = self.mp_face_detection.FaceDetection(
                    model_selection=0,
                    min_detection_confidence=0.5
                )
                self.detector_type = 'mediapipe'
                print("[OK] Face detector initialized (MediaPipe)")
                return True
            else:
                return False
                    
        except Exception as e:
            print(f"MediaPipe initialization failed: {e}")
            return False
    
    def _init_opencv_cascade(self):
        """Initialize OpenCV Haar Cascade face detector as fallback"""
        try:
            # Get OpenCV data path
            cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
            
            if os.path.exists(cascade_path):
                self.face_detector = cv2.CascadeClassifier(cascade_path)
                if not self.face_detector.empty():
                    self.detector_type = 'opencv_cascade'
                    print(f"[OK] Face detector initialized (OpenCV Haar Cascade)")
                    return True
                else:
                    print("[ERROR] Failed to load Haar Cascade")
            else:
                print(f"[ERROR] Haar Cascade file not found at {cascade_path}")
            
            return False
        except Exception as e:
            print(f"OpenCV Cascade initialization failed: {e}")
            return False
        
    def detect_faces(self, frame):
        """
        Detect faces in the frame
        Args:
            frame: Input video frame (BGR format)
        Returns:
            frame: Frame with face bounding boxes drawn
            bboxes: List of detected face bounding boxes
            face_count: Number of faces detected
        """
        if self.face_detector is None:
            return frame, [], 0
        
        if self.detector_type == 'mediapipe':
            return self._detect_mediapipe(frame)
        elif self.detector_type == 'opencv_cascade':
            return self._detect_opencv_cascade(frame)
        else:
            return frame, [], 0
    
    def _detect_mediapipe(self, frame):
        """Detect faces using MediaPipe"""
        try:
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.face_detector.process(frame_rgb)
            
            bboxes = []
            if results.detections:
                h, w, _ = frame.shape
                for detection in results.detections:
                    bbox_data = detection.location_data.bounding_box
                    x = int(max(0, bbox_data.xmin * w))
                    y = int(max(0, bbox_data.ymin * h))
                    width = int(min(bbox_data.width * w, w - x))
                    height = int(min(bbox_data.height * h, h - y))
                    
                    score = detection.score[0] if len(detection.score) > 0 else 0.9
                    
                    bboxes.append({
                        'bbox': (x, y, width, height),
                        'confidence': score
                    })
                    
                    # Draw rectangle and confidence
                    cv2.rectangle(frame, (x, y), (x + width, y + height), (0, 255, 0), 2)
                    cv2.putText(frame, f"Face: {score:.2f}", (x, y-5),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
            
            self.face_count = len(bboxes)
            return frame, bboxes, self.face_count
            
        except Exception as e:
            print(f"MediaPipe detection error: {e}")
            return frame, [], 0
    
    def _detect_opencv_cascade(self, frame):
        """Detect faces using OpenCV Haar Cascade"""
        try:
            # Convert to grayscale for detection
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Multi-scale detection
            faces = self.face_detector.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30),
                maxSize=(400, 400)
            )
            
            bboxes = []
            for (x, y, w, h) in faces:
                bboxes.append({
                    'bbox': (x, y, w, h),
                    'confidence': 0.85  # OpenCV cascade doesn't provide confidence
                })
                
                # Draw rectangle on frame
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(frame, f"Face {len(bboxes)}", (x, y-5),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            
            self.face_count = len(bboxes)
            return frame, bboxes, self.face_count
            
        except Exception as e:
            print(f"OpenCV detection error: {e}")
            return frame, [], 0
    
    def get_face_roi(self, frame, bbox):
        """
        Extract region of interest (face) from frame
        Args:
            frame: Input video frame
            bbox: Bounding box coordinates
        Returns:
            roi: Region of interest (face crop)
        """
        if bbox:
            x, y, w, h = bbox['bbox']
            roi = frame[y:y+h, x:x+w]
            return roi
        return None
    
    def draw_face_detection(self, frame, bboxes):
        """
        Draw face detection boxes on frame
        Args:
            frame: Input video frame
            bboxes: List of bounding boxes
        Returns:
            frame: Frame with boxes drawn
        """
        if bboxes:
            for bbox in bboxes:
                x, y, w, h = bbox['bbox']
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(frame, f"Face {len(bboxes)}", (x, y-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        return frame

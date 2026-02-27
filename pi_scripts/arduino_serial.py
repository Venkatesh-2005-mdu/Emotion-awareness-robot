"""
Arduino Serial Communication Module
Handles communication with Arduino for sensors/actuators
"""

import serial
import time
from typing import List, Tuple


class ArduinoCommunication:
    def __init__(self, port='COM3', baudrate=9600, timeout=1):
        """
        Initialize Arduino serial connection
        Args:
            port: Serial port (COM3 on Windows, /dev/ttyACM0 on Pi)
            baudrate: Baud rate
            timeout: Read timeout in seconds
        """
        self.port = port
        self.baudrate = baudrate
        self.timeout = timeout
        self.serial = None
        self.connect()
    
    def connect(self):
        """Establish serial connection"""
        try:
            self.serial = serial.Serial(self.port, self.baudrate, timeout=self.timeout)
            time.sleep(2)  # Wait for Arduino to initialize
            print(f"✓ Connected to Arduino on {self.port}")
            return True
        except Exception as e:
            print(f"✗ Error connecting to Arduino: {e}")
            return False
    
    def send_data(self, data: List[int]):
        """
        Send data to Arduino
        Args:
            data: List of integers to send (0-255)
        """
        try:
            if not self.serial:
                return False
            
            # Convert list to bytes
            payload = bytes(data)
            self.serial.write(payload)
            return True
        except Exception as e:
            print(f"Error sending data: {e}")
            return False
    
    def read_data(self, size=10) -> Tuple[bool, bytes]:
        """
        Read data from Arduino
        Args:
            size: Number of bytes to read
        Returns:
            (success, data)
        """
        try:
            if not self.serial or not self.serial.in_waiting:
                return False, b''
            
            data = self.serial.read(size)
            return True, data
        except Exception as e:
            print(f"Error reading data: {e}")
            return False, b''
    
    def send_emotion_signal(self, emotion: str):
        """
        Send emotion-based signal to Arduino
        Args:
            emotion: Emotion label
        """
        emotion_codes = {
            'Angry': 1,
            'Disgust': 2,
            'Fear': 3,
            'Happy': 4,
            'Neutral': 5,
            'Sad': 6,
            'Surprise': 7
        }
        
        code = emotion_codes.get(emotion, 0)
        self.send_data([code])
    
    def send_rgb_color(self, r: int, g: int, b: int):
        """
        Send RGB color values to Arduino
        Args:
            r, g, b: Color values (0-255)
        """
        # Protocol: [255, R, G, B] - 255 as command
        self.send_data([255, r, g, b])
    
    def close(self):
        """Close serial connection"""
        if self.serial:
            self.serial.close()
            print("Serial connection closed")
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


# Example usage based on your code
def example_face_detection_feedback():
    """Example: Send signal based on face detection"""
    arduino = ArduinoCommunication(port='COM3')
    
    try:
        import cv2
        from cvzone.FaceDetectionModule import FaceDetector
        
        detector = FaceDetector()
        cap = cv2.VideoCapture(0)
        
        while True:
            success, img = cap.read()
            img, bboxes = detector.findFaces(img)
            
            # Send signal based on face detection
            if bboxes:
                arduino.send_data([1])  # Face detected
                print(f"Faces detected: {len(bboxes)}")
            else:
                arduino.send_data([0])  # No face
                print("No face detected")
            
            cv2.imshow("Image", img)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
    
    finally:
        arduino.close()


if __name__ == "__main__":
    # Test connection
    arduino = ArduinoCommunication()
    
    # Send test signals
    print("Sending test signals...")
    arduino.send_data([1, 2, 3])
    
    # Send emotion
    arduino.send_emotion_signal('Happy')
    
    # Send RGB
    arduino.send_rgb_color(255, 0, 0)  # Red
    
    arduino.close()

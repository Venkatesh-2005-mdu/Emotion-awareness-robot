"""
Main Raspberry Pi Emotion Awareness Bot Script
Integrates Web UI, Face Detection, Emotion Classification, and OLED Display
"""

import os
import sys
import cv2
import threading
import time
from datetime import datetime
import json

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from backend.face_detector import FaceDetectionEngine
    from backend.emotion_detector import EmotionDetector
    from backend.speech_processor import SpeechProcessor
    from backend.openai_integration import EmotionAwareAI
    
    from oled_display import OLEDDisplay
    from arduino_serial import ArduinoCommunication
except ImportError as e:
    print(f"Warning: Some modules not available: {e}")
    OLEDDisplay = None
    ArduinoCommunication = None


class RaspberryPiBotEngine:
    def __init__(self):
        """Initialize Raspberry Pi bot engine"""
        print("Initializing Raspberry Pi Emotion Awareness Bot...")
        
        # Initialize components
        self.face_detector = FaceDetectionEngine()
        self.emotion_detector = EmotionDetector('models/emotion_model.h5')
        self.speech_processor = SpeechProcessor()
        self.ai_integration = EmotionAwareAI()
        
        # Initialize Pi-specific hardware
        self.oled = None
        self.arduino = None
        self.init_hardware()
        
        # State variables
        self.current_emotion = "Neutral"
        self.current_confidence = 0.0
        self.is_running = False
        self.recording = False
        
        print("✓ Initialization complete")
    
    def init_hardware(self):
        """Initialize Raspberry Pi hardware"""
        # Initialize OLED display
        if OLEDDisplay:
            try:
                self.oled = OLEDDisplay(i2c_address=0x3C)
                self.oled.display_message("Emotion Bot", "Starting...")
            except Exception as e:
                print(f"Warning: OLED initialization failed: {e}")
        
        # Initialize Arduino communication
        if ArduinoCommunication:
            try:
                self.arduino = ArduinoCommunication(port='/dev/ttyACM0', baudrate=9600)
            except Exception as e:
                print(f"Warning: Arduino initialization failed: {e}")
    
    def update_display(self):
        """Update OLED display with current emotion"""
        if self.oled:
            try:
                self.oled.display_emotion(self.current_emotion, self.current_confidence)
            except Exception as e:
                print(f"Error updating display: {e}")
    
    def send_emotion_signal(self):
        """Send emotion-based signal to Arduino"""
        if self.arduino:
            try:
                self.arduino.send_emotion_signal(self.current_emotion)
            except Exception as e:
                print(f"Error sending emotion signal: {e}")
    
    def run_video_stream(self):
        """Run continuous video stream with face and emotion detection"""
        print("Starting video stream...")
        
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("Error: Cannot access camera")
            return
        
        frame_count = 0
        
        while self.is_running:
            ret, frame = cap.read()
            if not ret:
                print("Error reading frame")
                break
            
            # Detect faces
            frame, bboxes, face_count = self.face_detector.detect_faces(frame)
            
            # Process detected faces
            if bboxes:
                for bbox in bboxes:
                    face_roi = self.face_detector.get_face_roi(frame, bbox)
                    if face_roi is not None and face_roi.size > 0:
                        emotion, confidence, predictions = self.emotion_detector.detect_emotion(face_roi)
                        
                        # Update global emotion
                        self.current_emotion = emotion
                        self.current_confidence = confidence
                        
                        # Draw on frame
                        x, y = bbox['bbox'][0], bbox['bbox'][1]
                        frame = self.emotion_detector.draw_emotion(frame, emotion, confidence, x, y-20)
            
            # Display frame (if display available)
            if frame_count % 10 == 0:
                self.update_display()
                self.send_emotion_signal()
            
            # Optional: Display on Pi's HDMI port
            # cv2.imshow('Emotion Detection', frame)
            # if cv2.waitKey(1) & 0xFF == ord('q'):
            #     break
            
            frame_count += 1
            time.sleep(0.03)  # ~30 FPS
        
        cap.release()
        print("Video stream ended")
    
    def run_voice_interaction(self):
        """Run voice-based interaction loop"""
        print("Voice interaction ready. Say something...")
        
        while self.is_running:
            try:
                # Record audio
                print("Listening...")
                if self.oled:
                    self.oled.display_status("Listening", "...")
                
                # Simulate recording (would use actual microphone input in production)
                # For now, this is a placeholder
                time.sleep(5)  # Listen for 5 seconds
                
            except Exception as e:
                print(f"Error in voice interaction: {e}")
                time.sleep(1)
    
    def process_audio_and_respond(self, audio_file_path):
        """
        Process audio file and generate response
        Args:
            audio_file_path: Path to audio file
        """
        try:
            if self.oled:
                self.oled.display_status("Processing", "Audio...")
            
            # Transcribe
            print("Transcribing audio...")
            text, _ = self.speech_processor.transcribe_audio(audio_file_path)
            
            if self.oled:
                self.oled.display_message("Transcribed:", text[:21])
            
            # Generate response
            print(f"Generating response for: {text}")
            response, status = self.ai_integration.generate_response(
                text, 
                self.current_emotion
            )
            
            if status == 'success':
                print(f"Response: {response}")
                
                if self.oled:
                    self.oled.display_message("Response:", response[:21])
                
                # Convert to speech
                print("Converting to speech...")
                self.speech_processor.text_to_speech(response)
                
                if self.oled:
                    self.oled.display_status("Done", "")
            else:
                print(f"Error: {response}")
                if self.oled:
                    self.oled.display_status("Error", "Response failed")
        
        except Exception as e:
            print(f"Error processing audio: {e}")
            if self.oled:
                self.oled.display_status("Error", str(e)[:21])
    
    def start(self):
        """Start the bot"""
        self.is_running = True
        
        if self.oled:
            self.oled.display_message("Emotion Bot", "Running...", "Streaming...", "")
        
        # Start video stream in main thread
        try:
            self.run_video_stream()
        except KeyboardInterrupt:
            print("\nShutdown requested")
        finally:
            self.stop()
    
    def stop(self):
        """Stop the bot"""
        self.is_running = False
        
        if self.oled:
            self.oled.show_shutdown_message()
        
        if self.arduino:
            self.arduino.close()
        
        print("Bot stopped")
    
    def log_session(self, log_file='emotion_bot_log.json'):
        """Log session data"""
        pass


def main():
    """Main entry point"""
    print("="*50)
    print("Raspberry Pi Emotion Awareness Bot")
    print("="*50)
    
    # Initialize Whisper model
    print("Loading Whisper model...")
    speech_processor = SpeechProcessor()
    speech_processor.initialize_whisper('base')
    print("✓ Whisper loaded")
    
    # Start bot
    bot = RaspberryPiBotEngine()
    
    try:
        bot.start()
    except KeyboardInterrupt:
        print("\nShutting down...")
        bot.stop()
    except Exception as e:
        print(f"Error: {e}")
        bot.stop()


if __name__ == '__main__':
    main()

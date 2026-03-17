"""
Main Flask Backend Application
Integrates face detection, emotion classification, speech processing, and OpenAI
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
import base64
import os
from datetime import datetime
import threading
import queue
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

# Import custom modules
from .face_detector import FaceDetectionEngine
from .emotion_detector_deepface import EmotionDetector  # Use DeepFace (accurate)
from .speech_processor import SpeechProcessor
from .openai_integration import EmotionAwareAI
from .oled_display import OLEDDisplay
from .arduino_serial_handler import initialize_arduino, send_to_arduino


# Configure Flask to use 'frontend' folder for templates and static files
template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'frontend'))
static_dir = template_dir  # Same directory for static files
app = Flask(__name__, template_folder=template_dir, static_folder=static_dir, static_url_path='')
CORS(app)

# Create emotion model if it doesn't exist
print("Checking emotion detection model...")
# No need to setup - DeepFace uses pre-trained model

# Initialize components
print("Initializing AI components...")
face_detector = FaceDetectionEngine()
emotion_detector = EmotionDetector()  # DeepFace with pre-trained model
speech_processor = SpeechProcessor()
ai_integration = EmotionAwareAI()
oled_display = OLEDDisplay(debug=True)  # Set debug=False for actual Raspberry Pi OLED

# Initialize Arduino serial connection (optional)
print("Initializing Arduino serial connection...")
arduino_handler = None
try:
    arduino_handler = initialize_arduino()  # Auto-detect port
    if arduino_handler and arduino_handler.connected:
        print("[OK] Arduino initialized and ready")
except Exception as e:
    print(f"[WARNING] Arduino not available: {e}")
    print("[INFO] System will continue without Arduino display")

# Using OpenAI Whisper API (cloud-based) - no local model initialization needed
print("[OK] Speech processor configured to use OpenAI Whisper API")

# Global variables for streaming
current_emotion = "Neutral"
current_confidence = 0.0
transcribed_text = ""
ai_response = ""
processing_queue = queue.Queue()


@app.route('/')
def index():
    """Serve the web UI"""
    return render_template('index.html')


@app.route('/api/initialize', methods=['POST'])
def initialize():
    """Initialize all models"""
    try:
        data = request.json
        
        # Whisper API is cloud-based, no local initialization needed
        # Just verify OpenAI API key is set
        if not os.getenv('OPENAI_API_KEY'):
            return jsonify({
                'status': 'warning',
                'message': 'OpenAI API key not found. Transcription may not work.'
            }), 200
        
        print("[OK] All systems initialized (using OpenAI Whisper API)")
        return jsonify({'status': 'success', 'message': 'Models initialized'}), 200
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500


@app.route('/api/process-frame', methods=['POST'])
def process_frame():
    """Process video frame for face detection and emotion"""
    try:
        # Get base64 encoded image from request
        data = request.json
        image_data = data.get('image')

        # Decode image
        image_bytes = base64.b64decode(image_data.split(',')[1])
        nparr = np.frombuffer(image_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        # Detect faces
        frame, bboxes, face_count = face_detector.detect_faces(frame)

        # Process each detected face
        emotions_detected = []
        if bboxes:
            for bbox in bboxes:
                face_roi = face_detector.get_face_roi(frame, bbox)
                if face_roi is not None and face_roi.size > 0:
                    emotion, confidence, emotion_dict = emotion_detector.detect_emotion(face_roi)
                    
                    # Draw emotion on frame
                    x, y, w, h = bbox['bbox'][0], bbox['bbox'][1], bbox['bbox'][2], bbox['bbox'][3]
                    
                    # Draw emotion label with background
                    label_text = f"{emotion}: {confidence*100:.1f}%"
                    (text_width, text_height), baseline = cv2.getTextSize(
                        label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2
                    )
                    label_y = max(y - 10, 20)
                    cv2.rectangle(frame, (x, label_y - text_height - 5), 
                                (x + text_width + 10, label_y + 5), (0, 255, 0), cv2.FILLED)
                    cv2.putText(frame, label_text, (x + 5, label_y), 
                              cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
                    
                    emotions_detected.append({
                        'emotion': emotion,
                        'confidence': float(confidence),
                        'all_emotions': {k: float(v) for k, v in emotion_dict.items()}
                    })
                    
                    # Update emotion in file (for cross-request persistence)
                    global current_emotion, current_confidence
                    current_emotion = emotion
                    current_confidence = confidence
                    try:
                        with open('emotion_state.txt', 'w') as f:
                            f.write(current_emotion)
                    except Exception as e:
                        print(f"[ERROR] Could not write emotion state: {e}")
                    print(f"[DEBUG] Updated emotion: {current_emotion}")

        # Encode processed frame back to base64
        _, buffer = cv2.imencode('.jpg', frame)
        processed_image = base64.b64encode(buffer).decode()

        return jsonify({
            'status': 'success',
            'processed_image': f"data:image/jpeg;base64,{processed_image}",
            'face_count': face_count,
            'emotions': emotions_detected
        }), 200

    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f"Frame processing error: {str(e)}"
        }), 500


@app.route('/api/transcribe-audio', methods=['POST'])
def transcribe_audio():
    """Transcribe audio file using OpenAI Whisper API (cloud-based)"""
    try:
        if 'audio' not in request.files:
            return jsonify({'status': 'error', 'message': 'No audio file provided'}), 400

        # Check OpenAI API key
        if not os.getenv('OPENAI_API_KEY'):
            return jsonify({
                'status': 'error',
                'message': 'OpenAI API key not configured. Set OPENAI_API_KEY in .env'
            }), 500

        audio_file = request.files['audio']
        audio_path = f"temp_audio_{datetime.now().timestamp()}.wav"
        audio_file.save(audio_path)

        # Transcribe using OpenAI Whisper API
        print(f"Transcribing audio file via OpenAI API: {audio_path}")
        text, result = speech_processor.transcribe_audio(audio_path)
        
        global transcribed_text
        transcribed_text = text
        
        print(f"Transcription complete: {text[:100]}...")

        # Clean up temp file
        if os.path.exists(audio_path):
            os.remove(audio_path)

        return jsonify({
            'status': 'success',
            'transcribed_text': text,
            'language': result.get('language', 'en'),
            'confidence': result.get('language_probability', 1.0)
        }), 200

    except Exception as e:
        print(f"Transcription error: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': f"Transcription error: {str(e)}"
        }), 500


@app.route('/api/generate-response', methods=['POST'])
def generate_response():
    """Generate AI response based on text and emotion"""
    try:
        data = request.json
        user_text = data.get('text', transcribed_text)
        emotion = data.get('emotion', current_emotion)
        emotion_probs = data.get('emotion_probabilities', {})

        # Generate response from OpenAI
        response, status = ai_integration.generate_response(user_text, emotion, emotion_probs)

        if status == 'success':
            global ai_response
            ai_response = response
            
            # Display on Pi OLED (if available)
            try:
                oled_display.show_emotion_response(emotion, response, current_confidence)
            except Exception as e:
                print(f"[WARNING] Pi OLED display error: {str(e)}")
            
            # Send to Arduino OLED (if available)
            try:
                if arduino_handler and arduino_handler.connected:
                    send_to_arduino(emotion, response)
            except Exception as e:
                print(f"[WARNING] Arduino display error: {str(e)}")
            
            return jsonify({
                'status': 'success',
                'response': response,
                'emotion': emotion,
                'confidence': current_confidence
            }), 200
        else:
            return jsonify({
                'status': 'error',
                'message': response
            }), 500

    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f"Response generation error: {str(e)}"
        }), 500


@app.route('/api/text-to-speech', methods=['POST'])
def text_to_speech():
    """Convert text to speech"""
    try:
        data = request.json
        text = data.get('text', ai_response)

        if not text:
            return jsonify({'status': 'error', 'message': 'No text provided'}), 400

        output_path = f"output_{datetime.now().timestamp()}.mp3"
        speech_processor.text_to_speech(text, output_path)

        # Read the audio file and encode as base64
        with open(output_path, 'rb') as f:
            audio_data = base64.b64encode(f.read()).decode()

        # Clean up temp file
        if os.path.exists(output_path):
            os.remove(output_path)

        return jsonify({
            'status': 'success',
            'audio': f"data:audio/mp3;base64,{audio_data}"
        }), 200

    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f"TTS error: {str(e)}"
        }), 500


@app.route('/api/status', methods=['GET'])
def status():
    """Get current status of emotion and transcription"""
    return jsonify({
        'current_emotion': current_emotion,
        'current_confidence': current_confidence,
        'transcribed_text': transcribed_text,
        'ai_response': ai_response
    }), 200


@app.route('/emotion', methods=['GET'])
def emotion():
    """Return current emotion as plain text for ESP8266 and browser"""
    # Read emotion and response from file/global for cross-request persistence
    try:
        with open('emotion_state.txt', 'r') as f:
            emotion_value = f.read().strip()
    except Exception as e:
        print(f"[ERROR] Could not read emotion state: {e}")
        emotion_value = current_emotion

    # Use global ai_response if available
    global ai_response
    response_value = ai_response if ai_response else ""
    print(f"[DEBUG] /emotion endpoint accessed, emotion_value={emotion_value}, response_value={response_value}")
    return jsonify({
        'emotion': emotion_value,
        'response': response_value
    }), 200


if __name__ == '__main__':
        app.run(debug=True, host='0.0.0.0', port=5000, threaded=False)

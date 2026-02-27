"""
Configuration Settings for Emotion Awareness Bot
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ============ API Configuration ============
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
WHISPER_MODEL = os.getenv('WHISPER_MODEL', 'base')

# ============ Server Configuration ============
FLASK_ENV = os.getenv('FLASK_ENV', 'development')
FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
HOST = os.getenv('HOST', '0.0.0.0')
PORT = int(os.getenv('PORT', 5000))

# ============ Raspberry Pi Configuration ============
PI_HOST = os.getenv('PI_HOST', '192.168.1.100')
PI_PORT = int(os.getenv('PI_PORT', 22))
PI_USER = os.getenv('PI_USER', 'pi')
PI_PASSWORD = os.getenv('PI_PASSWORD', 'raspberry')

# ============ OLED Display Configuration ============
OLED_I2C_ADDRESS = int(os.getenv('OLED_I2C_ADDRESS', '0x3C'), 16)
OLED_WIDTH = int(os.getenv('OLED_WIDTH', 128))
OLED_HEIGHT = int(os.getenv('OLED_HEIGHT', 32))

# ============ Arduino Serial Configuration ============
SERIAL_PORT = os.getenv('SERIAL_PORT', 'COM3')  # COM3 on Windows, /dev/ttyACM0 on Pi
SERIAL_BAUDRATE = int(os.getenv('SERIAL_BAUDRATE', 9600))

# ============ Audio Configuration ============
SAMPLE_RATE = int(os.getenv('SAMPLE_RATE', 16000))
CHUNK_SIZE = int(os.getenv('CHUNK_SIZE', 1024))

# ============ Model Configuration ============
EMOTION_MODEL_PATH = os.getenv('EMOTION_MODEL_PATH', 'models/emotion_model.h5')
FACE_DETECTION_CONFIDENCE = float(os.getenv('FACE_DETECTION_CONFIDENCE', 0.5))

# ============ Emotion Configuration ============
EMOTIONS = ['Angry', 'Disgust', 'Fear', 'Happy', 'Neutral', 'Sad', 'Surprise']

EMOTION_COLORS = {
    'Angry': (0, 0, 255),      # Red
    'Disgust': (0, 165, 255),  # Orange
    'Fear': (128, 0, 128),     # Purple
    'Happy': (0, 255, 0),      # Green
    'Neutral': (128, 128, 128), # Gray
    'Sad': (255, 0, 0),        # Blue
    'Surprise': (0, 255, 255)  # Yellow
}

# ============ TTS Configuration ============
TTS_RATE = 150  # Words per minute
TTS_VOLUME = 0.9  # 0-1
TTS_VOICE = 0  # Voice ID

# ============ AI Response Configuration ============
AI_MODEL = 'gpt-3.5-turbo'
AI_MAX_TOKENS = 150
AI_TEMPERATURE = 0.7

# ============ Logging Configuration ============
LOG_DIR = 'logs'
LOG_LEVEL = 'INFO'
LOG_FORMAT = '[%(asctime)s] %(levelname)s: %(message)s'

# ============ Feature Flags ============
ENABLE_FACE_DETECTION = True
ENABLE_EMOTION_DETECTION = True
ENABLE_SPEECH_RECOGNITION = True
ENABLE_AI_RESPONSE = True
ENABLE_TTS = True
ENABLE_OLED_DISPLAY = True
ENABLE_ARDUINO_SERIAL = True


def get_config_summary():
    """Get configuration summary"""
    return {
        'OpenAI API': 'Configured' if OPENAI_API_KEY else 'Not configured',
        'Whisper Model': WHISPER_MODEL,
        'Flask Environment': FLASK_ENV,
        'Emotion Model': EMOTION_MODEL_PATH,
        'OLED Display': f"I2C 0x{OLED_I2C_ADDRESS:02X}",
        'Serial Port': SERIAL_PORT,
        'Sample Rate': f"{SAMPLE_RATE} Hz",
        'AI Model': AI_MODEL,
        'TTS Voice Rate': f"{TTS_RATE} WPM"
    }

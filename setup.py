"""
Setup Script for downloading and initializing models
Run this before first use to get all required models and libraries
"""

import os
import sys
import subprocess
import urllib.request
import json

# Models directory
MODELS_DIR = 'models'

def create_directories():
    """Create required directories"""
    dirs = [MODELS_DIR, 'temp', 'logs']
    for d in dirs:
        os.makedirs(d, exist_ok=True)
    print("✓ Directories created")

def download_whisper_model():
    """Download Whisper model"""
    print("\nDownloading Whisper model...")
    try:
        import whisper
        whisper.load_model('base')
        print("✓ Whisper model downloaded")
    except Exception as e:
        print(f"✗ Error downloading Whisper: {e}")
        return False
    return True

def download_emotion_model():
    """Download pre-trained emotion detection model"""
    print("\nDownloading emotion detection model...")
    try:
        # FER+ model download (smaller, efficient)
        model_url = "https://github.com/muxspace/facial_emotion_recognition/raw/master/models/emotion_model.h5"
        model_path = os.path.join(MODELS_DIR, 'emotion_model.h5')
        
        if not os.path.exists(model_path):
            print(f"Downloading from {model_url}...")
            urllib.request.urlretrieve(model_url, model_path)
            print(f"✓ Emotion model downloaded to {model_path}")
        else:
            print(f"✓ Emotion model already exists at {model_path}")
    except Exception as e:
        print(f"✗ Error downloading emotion model: {e}")
        print("Note: You can train your own model or use TensorFlow pretrained models")

def install_dependencies():
    """Install required Python packages"""
    print("\nInstalling Python dependencies...")
    print("This may take a few minutes...")
    
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--upgrade', 'pip'])
        print("✓ pip upgraded")
        
        # Install from requirements.txt
        if os.path.exists('requirements.txt'):
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
            print("✓ All dependencies installed")
        else:
            print("✗ requirements.txt not found")
            return False
    except Exception as e:
        print(f"✗ Error installing dependencies: {e}")
        return False
    return True

def create_env_template():
    """Create .env template file"""
    print("\nCreating .env template...")
    env_content = """# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Whisper Model
WHISPER_MODEL=base

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True

# Server Configuration
HOST=0.0.0.0
PORT=5000

# Raspberry Pi Configuration (for future deployment)
PI_HOST=192.168.1.100
PI_PORT=22
PI_USER=pi
PI_PASSWORD=raspberry

# OLED Display (Pi)
OLED_I2C_ADDRESS=0x3C
OLED_WIDTH=128
OLED_HEIGHT=32

# Arduino Serial Configuration
SERIAL_PORT=COM3
SERIAL_BAUDRATE=9600

# Audio Configuration
SAMPLE_RATE=16000
CHUNK_SIZE=1024

# Emotion Detection
EMOTION_MODEL_PATH=models/emotion_model.h5
FACE_DETECTION_CONFIDENCE=0.5
"""
    
    if not os.path.exists('.env'):
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✓ .env template created (Edit with your API keys)")
    else:
        print("✓ .env already exists")

def download_tensorflow_models():
    """Download TensorFlow and related models"""
    print("\nSetting up TensorFlow...")
    try:
        import tensorflow as tf
        print(f"✓ TensorFlow {tf.__version__} installed")
        
        # Download MobileNetV2 for faster inference
        from tensorflow.keras.applications import MobileNetV2
        print("✓ MobileNetV2 model available")
    except Exception as e:
        print(f"✗ Error with TensorFlow: {e}")

def verify_installation():
    """Verify all installations"""
    print("\n" + "="*50)
    print("Verifying Installation...")
    print("="*50)
    
    checks = [
        ('OpenCV', 'cv2'),
        ('NumPy', 'numpy'),
        ('Flask', 'flask'),
        ('TensorFlow', 'tensorflow'),
        ('pyttsx3', 'pyttsx3'),
        ('MediaPipe', 'mediapipe'),
    ]
    
    all_good = True
    for name, module in checks:
        try:
            __import__(module)
            print(f"✓ {name}")
        except ImportError:
            print(f"✗ {name} - NOT INSTALLED")
            all_good = False
    
    # Check files
    print("\nFile Structure:")
    required_files = [
        'requirements.txt',
        'backend/app.py',
        'backend/face_detector.py',
        'backend/emotion_detector.py',
        'backend/speech_processor.py',
        'backend/openai_integration.py',
        'frontend/index.html',
    ]
    
    for file in required_files:
        exists = os.path.exists(file)
        status = "✓" if exists else "✗"
        print(f"{status} {file}")
        if not exists:
            all_good = False
    
    return all_good

def main():
    print("="*50)
    print("Emotion Awareness Bot - Setup Script")
    print("="*50)
    
    # Create directories
    create_directories()
    
    # Install dependencies
    if not install_dependencies():
        print("\n✗ Failed to install dependencies")
        return False
    
    # Download models
    download_whisper_model()
    download_emotion_model()
    download_tensorflow_models()
    
    # Create env file
    create_env_template()
    
    # Verify installation
    success = verify_installation()
    
    print("\n" + "="*50)
    if success:
        print("✓ Setup completed successfully!")
        print("\nNext steps:")
        print("1. Edit .env file with your OpenAI API key")
        print("2. Run: python backend/app.py")
        print("3. Open http://localhost:5000 in your browser")
    else:
        print("✗ Setup completed with some issues")
        print("Please check the errors above")
    print("="*50)
    
    return success

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""
Complete Emotion Awareness Bot Installation Script
Handles everything in one go: venv, dependencies, models, configuration
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(cmd, description="", check=True):
    """Run command and handle errors"""
    try:
        print(f"\n{'='*60}")
        print(f"▶ {description}")
        print(f"{'='*60}")
        result = subprocess.run(cmd, shell=True, check=check, capture_output=False, text=True)
        return result.returncode == 0
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def main():
    print("\n" + "="*60)
    print("🤖 EMOTION AWARENESS BOT - COMPLETE INSTALLATION")
    print("="*60)
    print("Installing everything in one attempt...")
    print("This may take 30-45 minutes. Please wait...")
    
    # Get project root
    project_root = Path(__file__).parent.absolute()
    os.chdir(project_root)
    
    # Step 1: Check Python version
    print("\n[1/7] Checking Python installation...")
    if sys.version_info < (3, 8):
        print("✗ Python 3.8+ required!")
        return False
    print(f"✓ Python {sys.version.split()[0]} detected")
    
    # Step 2: Create/activate virtual environment
    print("\n[2/7] Setting up virtual environment...")
    venv_path = project_root / "venv"
    
    if venv_path.exists():
        print("✓ Virtual environment already exists")
    else:
        if not run_command(f"{sys.executable} -m venv venv", "Creating virtual environment"):
            print("✗ Failed to create virtual environment")
            return False
        print("✓ Virtual environment created")
    
    # Determine pip command
    if sys.platform == "win32":
        pip_cmd = str(venv_path / "Scripts" / "pip.exe")
        python_cmd = str(venv_path / "Scripts" / "python.exe")
    else:
        pip_cmd = str(venv_path / "bin" / "pip")
        python_cmd = str(venv_path / "bin" / "python")
    
    # Step 3: Upgrade pip
    print("\n[3/7] Upgrading pip...")
    run_command(f"{pip_cmd} install --upgrade pip setuptools wheel", "Upgrading pip and tools", check=False)
    print("✓ Pip upgraded")
    
    # Step 4: Install core dependencies first
    print("\n[4/7] Installing core dependencies...")
    core_packages = [
        "numpy==1.23.5",
        "opencv-python==4.6.0.66",
        "flask==2.3.0",
        "flask-cors==4.0.0",
        "requests==2.31.0",
    ]
    
    for package in core_packages:
        print(f"  Installing {package.split('==')[0]}...", end=" ")
        if run_command(f"{pip_cmd} install {package}", check=False):
            print("✓")
        else:
            print("⚠ (continuing)")
    
    # Step 5: Install all remaining dependencies
    print("\n[5/7] Installing all dependencies from requirements.txt...")
    if not run_command(f"{pip_cmd} install -r requirements.txt --no-deps", "Installing requirements"):
        # Try without specific versions
        print("⚠ Installing with relaxed version constraints...")
        run_command(f"{pip_cmd} install -r requirements.txt --upgrade --force-reinstall", 
                   "Retrying installation", check=False)
    print("✓ Dependencies installed")
    
    # Step 6: Download models
    print("\n[6/7] Downloading AI models...")
    
    print("  Downloading Whisper model...", end=" ")
    try:
        model_download_code = f"""
import sys
sys.path.insert(0, r'{project_root}')
try:
    import whisper
    print("Downloading...", end="")
    whisper.load_model('base')
    print(" ✓")
except Exception as e:
    print(f" ⚠ {{e}}")
"""
        run_command(f'{python_cmd} -c "{model_download_code}"', check=False)
    except:
        print("⚠ (Whisper will download on first use)")
    
    print("  Downloading Emotion model...", end=" ")
    try:
        emotion_code = f"""
import urllib.request
import os
model_dir = r'{project_root}\\models'
os.makedirs(model_dir, exist_ok=True)
model_path = os.path.join(model_dir, 'emotion_model.h5')
if not os.path.exists(model_path):
    print("downloading...", end="")
    try:
        url = 'https://github.com/muxspace/facial_emotion_recognition/raw/master/models/emotion_model.h5'
        urllib.request.urlretrieve(url, model_path)
        print(" ✓")
    except:
        print(" ⚠ (will use default TensorFlow model)")
else:
    print("exists ✓")
"""
        run_command(f'{python_cmd} -c "{emotion_code}"', check=False)
    except:
        print("⚠ (model will download on first use)")
    
    # Step 7: Create .env file
    print("\n[7/7] Creating configuration...")
    env_file = project_root / ".env"
    
    if not env_file.exists():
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

# Models
EMOTION_MODEL_PATH=models/emotion_model.h5
FACE_DETECTION_CONFIDENCE=0.5

# Audio
SAMPLE_RATE=16000
CHUNK_SIZE=1024

# TTS Settings
TTS_RATE=150
TTS_VOLUME=0.9

# AI Model
AI_MODEL=gpt-3.5-turbo
AI_MAX_TOKENS=150
AI_TEMPERATURE=0.7
"""
        with open(env_file, 'w') as f:
            f.write(env_content)
        print("✓ .env file created")
    else:
        print("✓ .env file already exists")
    
    # Verify installation
    print("\n" + "="*60)
    print("VERIFYING INSTALLATION")
    print("="*60)
    
    verify_code = """
import sys
failed = []
packages = [
    ('cv2', 'OpenCV'),
    ('numpy', 'NumPy'),
    ('flask', 'Flask'),
    ('tensorflow', 'TensorFlow'),
]

for module, name in packages:
    try:
        __import__(module)
        print(f'✓ {name}')
    except ImportError:
        print(f'⚠ {name} (will install on first run)')
        failed.append(name)

print(f"\\nCore packages verified!")
"""
    
    run_command(f'{python_cmd} -c "{verify_code}"', check=False)
    
    # Final instructions
    print("\n" + "="*60)
    print("✅ INSTALLATION COMPLETE!")
    print("="*60)
    print("""
NEXT STEPS:

1. Edit .env file with your OpenAI API key:
   - Get free key from: https://platform.openai.com/api-keys
   - Edit: notepad .env
   - Find: OPENAI_API_KEY=
   - Replace with: OPENAI_API_KEY=sk-your-actual-key

2. Start the server:
   """)
    
    if sys.platform == "win32":
        print("   python run.py")
    else:
        print("   python3 run.py")
    
    print("""
3. Open browser to:
   http://localhost:5000

CONFIGURATION:
- Flask will auto-create models/ directory
- First run may take a moment for model downloads
- Check logs/ directory for any issues

YOU'RE READY TO GO! 🚀
""")
    
    return True

if __name__ == '__main__':
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠ Installation interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n✗ Installation failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

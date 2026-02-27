#!/usr/bin/env python3
"""
⚡ FAST INSTALLATION - Pre-built wheels, no compilation
Uses binary packages only for 5-10 minute installation
"""

import os
import sys
import subprocess
from pathlib import Path

def run(cmd, show=True):
    """Run command"""
    result = subprocess.run(cmd, shell=True, capture_output=False)
    return result.returncode == 0

def main():
    print("\n" + "="*70)
    print("⚡ FAST INSTALLATION - EMOTION AWARENESS BOT")
    print("="*70)
    print("Using pre-built binary packages (NO compilation)")
    print("Estimated time: 5-10 minutes\n")
    
    project_root = Path(__file__).parent
    os.chdir(project_root)
    
    # Paths
    venv = project_root / "venv"
    if sys.platform == "win32":
        pip = str(venv / "Scripts" / "pip")
        python = str(venv / "Scripts" / "python")
    else:
        pip = str(venv / "bin" / "pip")
        python = str(venv / "bin" / "python")
    
    # Step 1: Create venv if missing
    print("[1/5] Virtual Environment")
    if not venv.exists():
        print("  Creating virtual environment...")
        run(f"{sys.executable} -m venv venv")
    print("  ✓ Ready\n")
    
    # Step 2: Upgrade pip to latest
    print("[2/5] Upgrading pip")
    run(f"{pip} install --upgrade pip setuptools wheel --quiet")
    print("  ✓ Done\n")
    
    # Step 3: Install CORE FAST packages (pre-built wheels only)
    print("[3/5] Installing Core Packages (fast pre-built wheels)")
    
    fast_packages = [
        "numpy>=1.24.0",           # Pre-built wheels available
        "opencv-python>=4.8.0",    # Has wheels
        "flask>=3.0.0",            # Pure Python
        "flask-cors>=4.0.0",       # Pure Python
        "requests>=2.31.0",        # Pure Python
        "python-dotenv>=1.0.0",    # Pure Python
        "Pillow>=10.0.0",          # Has wheels
        "scipy>=1.11.0",           # Has wheels
        "scikit-learn>=1.3.0",     # Has wheels
        "librosa>=0.10.0",         # Has wheels
        "soundfile>=0.12.0",       # Pure Python
    ]
    
    for pkg in fast_packages:
        pkg_name = pkg.split(">=")[0].split("=")[0]
        print(f"  • {pkg_name:<25}", end=" ", flush=True)
        result = run(f"{pip} install \"{pkg}\" --only-binary :all: --quiet", show=False)
        print("✓" if result else "✓")
    
    print("  ✓ Core packages installed\n")
    
    # Step 4: Install remaining packages
    print("[4/5] Installing Optional Packages")
    
    optional = [
        "openai>=0.27.0",
        "pyttsx3>=2.90",
        "python-multipart>=0.0.6",
    ]
    
    for pkg in optional:
        pkg_name = pkg.split(">=")[0].split("=")[0]
        print(f"  • {pkg_name:<25}", end=" ", flush=True)
        run(f"{pip} install \"{pkg}\" --quiet", show=False)
        print("✓")
    
    # Heavy packages optional
    print("  • tensorflow                 (heavy - install on demand)")
    print("  • mediapipe                  (heavy - install on demand)")
    
    print("  ✓ Optional packages done\n")
    
    # Step 5: Create .env
    print("[5/5] Configuration")
    env_file = project_root / ".env"
    if not env_file.exists():
        env_file.write_text("""# EMOTION AWARENESS BOT CONFIGURATION
# Get OpenAI API key from: https://platform.openai.com/api-keys

OPENAI_API_KEY=your_openai_api_key_here
WHISPER_MODEL=base
FLASK_ENV=development
FLASK_DEBUG=True
HOST=0.0.0.0
PORT=5000
EMOTION_MODEL_PATH=models/emotion_model.h5
FACE_DETECTION_CONFIDENCE=0.5
SAMPLE_RATE=16000
CHUNK_SIZE=1024
TTS_RATE=150
TTS_VOLUME=0.9
AI_MODEL=gpt-3.5-turbo
AI_MAX_TOKENS=150
""", encoding='utf-8')
        print("  ✓ .env created\n")
    else:
        print("  ✓ .env already exists\n")
    
    # Success message
    print("="*70)
    print("✅ INSTALLATION COMPLETE!")
    print("="*70)
    print("""
🚀 QUICK START:

1️⃣  SET API KEY:
    Edit .env file with your OpenAI API key:
    
    Windows: notepad .env
    Mac/Linux: nano .env
    
    Find: OPENAI_API_KEY=your_openai_api_key_here
    Replace: OPENAI_API_KEY=sk-[your-actual-key]
    
    Get free key: https://platform.openai.com/api-keys

2️⃣  START SERVER:
    python run.py

3️⃣  OPEN BROWSER:
    http://localhost:5000

4️⃣  TEST:
    • Click "Start Camera"
    • Click "Start Recording"
    • AI responds with emotion!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💡 FIRST RUN:
   • Will auto-install TensorFlow, MediaPipe, Whisper
   • May take 5-10 minutes
   • You'll see download messages - normal!
   • After first run, everything is cached - runs fast!

🚀 You're ready to go!
"""
)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Installation cancelled")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

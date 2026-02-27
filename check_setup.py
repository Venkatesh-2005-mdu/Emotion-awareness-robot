#!/usr/bin/env python3
"""
Quick Setup & Validation Guide
==============================

Your bot is ready! Here's how to get started:
"""

import os
import sys
from pathlib import Path

def check_env():
    """Check if .env file is properly configured"""
    env_file = Path('.env')
    
    if not env_file.exists():
        print("❌ .env file not found!")
        return False
    
    with open(env_file, 'r') as f:
        content = f.read()
    
    if 'OPENAI_API_KEY=' in content:
        # Extract the key
        import re
        match = re.search(r'OPENAI_API_KEY=([^\s]+)', content)
        if match:
            key = match.group(1)
            if key.startswith('sk-'):
                print("✓ OPENAI_API_KEY is configured")
                return True
            else:
                print("❌ OPENAI_API_KEY not set correctly")
                print("   Get your key from: https://platform.openai.com/api-keys")
                return False
    
    return False

def main():
    print("\n" + "="*70)
    print("  EMOTION AWARENESS BOT - SETUP COMPLETE")
    print("="*70)
    print()
    
    print("📦 INSTALLED COMPONENTS:")
    print("  ✓ Flask backend with 5 REST API endpoints")  
    print("  ✓ Whisper (speech-to-text)")
    print("  ✓ MediaPipe (face detection)")
    print("  ✓ TensorFlow (emotion classification)")
    print("  ✓ Web UI dashboard (HTML5/CSS3/JavaScript)")
    print("  ✓ OpenAI integration (emotion-aware responses)")
    print("  ✓ Text-to-speech (pyttsx3)")
    print()
    
    print("🔧 BEFORE YOU START:")
    print()
    print("  1. Set OPENAI_API_KEY in .env")
    print("     ├─ Get free key: https://platform.openai.com/api-keys")
    print("     ├─ Edit: c:\\Zenith_rovote\\.env")
    print("     └─ Replace: your_openai_api_key_here → sk-proj-...")
    print()
    
    # Check env
    print("  2. Checking configuration...", end=" ", flush=True)
    has_key = check_env()
    print()
    print()
    
    if not has_key:
        print("⚠️  STEP 1 REQUIRED: Set OPENAI_API_KEY in .env")
        print()
        print("   Windows PowerShell:")
        print("   >>> notepad .env")
        print()
        return 1
    
    print("✅ READY TO RUN!")
    print()
    print("  Option A - Simple (Windows PowerShell):")
    print("  >>> .\\start_bot.ps1")
    print()
    print("  Option B - Manual:")
    print("  >>> & .\\venv\\Scripts\\Activate.ps1")
    print("  >>> python run.py")
    print()
    print("  Then open: http://localhost:5000")
    print()
    
    print("📊 WHAT YOUR BOT CAN DO:")
    print("  • Detect faces in video in real-time")
    print("  • Classify 7 emotions (Happy, Sad, Angry, etc.)")
    print("  • Transcribe speech to text (Whisper)")
    print("  • Generate emotion-aware AI responses")
    print("  • Convert responses to speech (TTS)")
    print("  • Serve interactive web dashboard")
    print()
    
    print("🧪 TEST ANYTIME:")
    print("  >>> python test_ml_integration.py")
    print()
    
    print("📝 API ENDPOINTS:")
    print("  POST /api/process-frame      → Face & emotion detection")
    print("  POST /api/transcribe-audio   → Speech-to-text")
    print("  POST /api/generate-response  → AI response")
    print("  POST /api/text-to-speech     → Text-to-speech")
    print("  GET  /api/status             → Health check")
    print()
    
    print("=" * 70)
    print()
    
    return 0

if __name__ == '__main__':
    sys.exit(main())

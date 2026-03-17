#!/usr/bin/env python
"""Test OpenAI Whisper API specifically"""

import os
from dotenv import load_dotenv
from openai import OpenAI
import tempfile

# Load .env
load_dotenv('.env')
api_key = os.getenv('OPENAI_API_KEY')

client = OpenAI(api_key=api_key)

print("Testing OpenAI Whisper API...")

# Create a test audio file (silence)
try:
    import numpy as np
    import scipy.io.wavfile as wavfile
    
    # Create 1 second of silence at 16kHz
    sr = 16000
    duration = 1
    samples = np.zeros(sr * duration, dtype=np.int16)
    
    # Save to temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as f:
        temp_path = f.name
        wavfile.write(temp_path, sr, samples)
    
    print(f"Test audio file created: {temp_path}")
    
    # Try to transcribe
    print("Calling Whisper API...")
    with open(temp_path, 'rb') as audio_file:
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file,
            language="en"
        )
    
    print(f"✓ Whisper API is WORKING")
    print(f"  Transcribed text: '{transcript.text}'")
    
    # Clean up
    os.unlink(temp_path)
    
except FileNotFoundError:
    print("✗ Cannot create audio test file - scipy not available")
    print("  But Whisper API connection should work")
except Exception as e:
    print(f"✗ Whisper API Error: {str(e)}")
    print(f"  Full error: {type(e).__name__}: {e}")

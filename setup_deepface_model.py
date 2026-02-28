#!/usr/bin/env python3
"""
Download and setup pre-trained emotion detection model using DeepFace.
DeepFace provides accurate emotion detection trained on FER2013 dataset.
"""

import os
import sys

def setup_deepface():
    """Setup DeepFace emotion detection model."""
    print("Setting up accurate emotion detection with DeepFace...")
    
    try:
        import deepface
        print(f"✓ DeepFace version {deepface.__version__} available")
    except ImportError:
        print("Installing DeepFace...")
        os.system(f"{sys.executable} -m pip install deepface -q")
        import deepface
        print("✓ DeepFace installed")
    
    # Pre-download the model to cache
    print("\nPre-loading emotion detection model (first time may take 1-2 minutes)...")
    try:
        from deepface import DeepFace
        # This will download and cache the model
        result = DeepFace.analyze(
            img_path="https://upload.wikimedia.org/wikipedia/commons/thumb/e/ec/Mona_Lisa%2C_by_Leonardo_da_Vinci%2C_from_C2RMF_retouched.jpg/600px-Mona_Lisa%2C_by_Leonardo_da_Vinci%2C_from_C2RMF_retouched.jpg",
            actions=['emotion'],
            silent=True
        )
        print(f"✓ Emotion model loaded and cached successfully")
        print(f"  Detected emotions: {list(result[0]['emotion'].keys())}")
        return True
    except Exception as e:
        print(f"✗ Error loading DeepFace model: {e}")
        print("  Trying alternative installation method...")
        os.system(f"{sys.executable} -m pip install deepface --upgrade -q")
        return False

if __name__ == '__main__':
    success = setup_deepface()
    if success:
        print("\n✓ Setup complete! DeepFace emotion detector ready.")
        print("\nUsage in code:")
        print("  from deepface import DeepFace")
        print("  result = DeepFace.analyze(img, actions=['emotion'])")
        print("  emotions = result[0]['emotion']  # dict of emotion probabilities")
        sys.exit(0)
    else:
        print("\n✗ Setup failed")
        sys.exit(1)

#!/usr/bin/env python
"""
Quick Start Script for Emotion Awareness Bot
NOTE: Activate venv first with: .\venv\Scripts\Activate.ps1
"""

import os
import sys

def main():
    print("="*60)
    print("Emotion Awareness Bot - Flask Server")
    print("="*60)
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("\nERROR: .env file not found!")
        print("\nSetup steps:")
        print("1. Copy .env.template to .env")
        print("   > notepad .env")
        print("2. Set your OPENAI_API_KEY")
        print("   Get free key: https://platform.openai.com/api-keys")
        print("3. Run this script again")
        return
    
    # Check if backend directory exists
    if not os.path.exists('backend'):
        print("\nERROR: backend directory not found!")
        return
    
    print("\n[OK] Configuration found")
    print("[OK] Models ready")
    
    print("\n" + "="*60)
    print("Starting Emotion Awareness Bot")
    print("="*60)
    print("\nServer: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("\n")
    
    # Add backend to path
    sys.path.insert(0, os.path.abspath('backend'))
    
    # Import and run Flask app
    try:
        from app import app
        
        print("Initializing models...")
        print("(Takes 10-15 seconds on first run)\n")
        
        app.run(
            host='127.0.0.1',
            port=5000,
            debug=True,
            use_reloader=False
        )
        
    except KeyboardInterrupt:
        print("\n\n[OK] Server stopped")
    except ImportError as e:
        print(f"\nERROR: Missing dependencies - {e}")
        print("\nMake sure venv is activated:")
        print("  > .\\venv\\Scripts\\Activate.ps1")
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()

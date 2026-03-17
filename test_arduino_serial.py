#!/usr/bin/env python
"""
Arduino Serial Communication Diagnostic
Tests if messages are being sent correctly to Arduino
"""

import os
import sys
from dotenv import load_dotenv

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from arduino_serial_handler import ArduinoSerialHandler
import time

def test_arduino_communication():
    """Test Arduino serial communication"""
    
    print("=" * 60)
    print("Arduino Serial Communication Diagnostic")
    print("=" * 60)
    
    # Initialize handler
    print("\n1. Initializing Arduino handler...")
    handler = ArduinoSerialHandler()
    
    if not handler.connected:
        print("\n[ERROR] Arduino is not connected!")
        print("Troubleshooting:")
        print("  1. Check USB cable connection")
        print("  2. Check if Arduino port is correct (should see in Device Manager)")
        print("  3. Try uploading a test sketch to Arduino")
        return False
    
    print("[OK] Arduino connected successfully")
    
    # Test messages
    test_cases = [
        ("Happy", "You are doing great!"),
        ("Sad", "Don't worry, things will get better soon."),
        ("Angry", "Take a deep breath and calm down."),
        ("Fear", "You are safe, don't be scared."),
        ("Surprise", "Wow, that was unexpected!"),
        ("Disgust", "That's not pleasant, let's move on."),
        ("Neutral", "Hello, how are you feeling today?"),
    ]
    
    print("\n2. Testing emotion messages...")
    print("-" * 60)
    
    for emotion, response in test_cases:
        print(f"\nSending: {emotion} → {response[:40]}...")
        success = handler.send_emotion(emotion, response)
        
        if success:
            print(f"  [✓] Message sent successfully")
        else:
            print(f"  [✗] Failed to send message")
        
        time.sleep(1)  # Wait between messages
    
    print("\n" + "=" * 60)
    print("Test complete!")
    print("=" * 60)
    print("\nWhat to check on Arduino:")
    print("1. Open Arduino IDE → Tools → Serial Monitor")
    print("2. Set baud rate to 9600")
    print("3. Wait for messages to arrive")
    print("4. Check if OLED displays emotion + scrolling text")
    print("\nIf not working:")
    print("  □ Check USB cable (try different port)")
    print("  □ Verify Arduino sketch is uploaded correctly")
    print("  □ Check OLED I2C address (should be 0x3C)")
    print("  □ Run serial_diagnostic.ino to see raw data")
    
    handler.disconnect()
    return True

if __name__ == "__main__":
    test_arduino_communication()

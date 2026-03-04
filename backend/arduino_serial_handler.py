"""
Arduino Serial Handler
Sends emotion and AI response text to Arduino via USB serial connection
"""

import serial
import time
import os
from typing import Tuple


class ArduinoSerialHandler:
    def __init__(self, port=None, baudrate=9600, timeout=1):
        """
        Initialize serial connection to Arduino
        
        Args:
            port: Serial port (e.g., 'COM3', '/dev/ttyUSB0'). Auto-detect if None
            baudrate: Serial baud rate (default 9600)
            timeout: Serial read timeout in seconds
        """
        self.port = port
        self.baudrate = baudrate
        self.timeout = timeout
        self.serial_conn = None
        self.connected = False
        
        # Auto-detect port if not specified
        if self.port is None:
            self.port = self._auto_detect_port()
        
        # Try to connect
        self.connect()
    
    def _auto_detect_port(self):
        """Auto-detect Arduino port (Windows: COM*, Unix: /dev/ttyUSB* or /dev/ttyACM*)"""
        try:
            import serial.tools.list_ports
            ports = serial.tools.list_ports.comports()
            
            for port, desc, hwid in ports:
                if 'Arduino' in desc or 'USB' in desc:
                    print(f"[OK] Arduino detected on port: {port}")
                    return port
            
            # Fallback to first available port
            if ports:
                print(f"[WARNING] Arduino not in description, using port: {ports[0].device}")
                return ports[0].device
        except Exception as e:
            print(f"[WARNING] Auto-detection failed: {e}")
        
        # Default ports by OS
        import sys
        if sys.platform.startswith('win'):
            return 'COM3'  # Common default on Windows
        else:
            return '/dev/ttyUSB0'  # Common default on Linux/Mac
    
    def connect(self):
        """Establish serial connection to Arduino"""
        try:
            self.serial_conn = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                timeout=self.timeout
            )
            time.sleep(2)  # Wait for Arduino to reset after connection
            self.connected = True
            print(f"[OK] Connected to Arduino on {self.port}")
            return True
        except Exception as e:
            print(f"[ERROR] Failed to connect to Arduino: {e}")
            print(f"[ERROR] Trying to use port: {self.port}")
            print(f"[TIP] Check if Arduino is connected and correct port is selected")
            self.connected = False
            return False
    
    def send_emotion(self, emotion: str, response: str) -> bool:
        """
        Send emotion and AI response to Arduino
        
        Format: "EMOTION:Happy|RESPONSE:Your response text here\n"
        
        Args:
            emotion: Emotion label (Happy, Sad, Angry, Fear, Neutral, Surprise, Disgust)
            response: AI response text (will be wrapped on OLED)
        
        Returns:
            True if sent successfully, False otherwise
        """
        if not self.connected:
            print("[WARNING] Arduino not connected. Skipping display update.")
            return False
        
        try:
            # Limit response length to prevent buffer overflow
            if len(response) > 150:
                response = response[:147] + "..."
            
            # Format message for Arduino
            message = f"EMOTION:{emotion}|RESPONSE:{response}\n"
            
            # Send to Arduino
            self.serial_conn.write(message.encode('utf-8'))
            print(f"[OK] Sent to Arduino: {emotion} - {response[:50]}...")
            return True
        
        except Exception as e:
            print(f"[ERROR] Failed to send to Arduino: {e}")
            self.connected = False
            return False
    
    def disconnect(self):
        """Close serial connection"""
        try:
            if self.serial_conn and self.serial_conn.is_open:
                self.serial_conn.close()
                self.connected = False
                print("[OK] Arduino connection closed")
        except Exception as e:
            print(f"[WARNING] Error closing connection: {e}")
    
    def __del__(self):
        """Cleanup on object destruction"""
        self.disconnect()


# Global instance
_arduino_handler = None


def initialize_arduino(port=None):
    """Initialize global Arduino serial handler"""
    global _arduino_handler
    _arduino_handler = ArduinoSerialHandler(port=port)
    return _arduino_handler


def send_to_arduino(emotion: str, response: str) -> bool:
    """Send emotion and response to Arduino"""
    global _arduino_handler
    if _arduino_handler is None:
        print("[WARNING] Arduino handler not initialized")
        return False
    return _arduino_handler.send_emotion(emotion, response)


def get_arduino_handler():
    """Get global Arduino handler instance"""
    global _arduino_handler
    return _arduino_handler

"""
OLED Display Module for Raspberry Pi
Displays emotion face, response text, and status information on 128x64 OLED display
"""

import os
from typing import Optional


class OLEDDisplay:
    """OLED Display handler for showing emotions and responses"""
    
    EMOTION_FACES = {
        'Happy': ':-)',
        'Sad': ':-(',
        'Angry': '>:-(',
        'Disgust': ':-P',
        'Fear': 'o_o',
        'Surprise': ':-O',
        'Neutral': ':-|'
    }
    
    # Emoji bytes for 128x64 display
    EMOTION_EMOJIS = {
        'Happy': '😊',
        'Sad': '😢',
        'Angry': '😤',
        'Disgust': '🤢',
        'Fear': '😨',
        'Surprise': '😮',
        'Neutral': '😐'
    }
    
    def __init__(self, i2c_address: int = 0x3C, debug: bool = False):
        """
        Initialize OLED display
        
        Args:
            i2c_address: I2C address of OLED (default 0x3C for 128x64)
            debug: Enable debug mode (prints to console instead of display)
        """
        self.debug = debug
        self.i2c_address = i2c_address
        self.device = None
        self.width = 128
        self.height = 64
        
        # Try to initialize display
        try:
            import board
            import busio
            from adafruit_ssd1306 import SSD1306_I2C
            from PIL import Image, ImageDraw, ImageFont
            
            i2c = busio.I2C(board.SCL, board.SDA)
            self.device = SSD1306_I2C(self.width, self.height, i2c, addr=i2c_address)
            self.ImageDraw = ImageDraw
            self.Image = Image
            print("[OK] OLED display initialized on Raspberry Pi")
        except Exception as e:
            if not debug:
                print(f"[WARNING] OLED display not available: {str(e)}")
                print("[INFO] Running in console debug mode")
            self.device = None
    
    def show_emotion_response(self, emotion: str, response_text: str, confidence: float = 0.0):
        """
        Display emotion face and response on OLED
        
        Args:
            emotion: Detected emotion label
            response_text: AI response text to display
            confidence: Confidence score (0-1)
        """
        if self.debug or self.device is None:
            # Console output version
            face = self.EMOTION_FACES.get(emotion, ':-|')
            emoji = self.EMOTION_EMOJIS.get(emotion, '😊')
            print(f"\n{'='*50}")
            print(f"  {emoji} {emotion.upper()} (confidence: {confidence:.1%})")
            print(f"  {face}")
            print(f"{'='*50}")
            print(f"  AI Response: {response_text}")
            print(f"{'='*50}\n")
            return
        
        try:
            # Create image on display
            image = self.Image.new('1', (self.width, self.height))
            draw = self.ImageDraw.Draw(image)
            
            # Clear display
            draw.rectangle((0, 0, self.width, self.height), outline=0, fill=0)
            
            # Get emotion emoji
            emoji = self.EMOTION_EMOJIS.get(emotion, '😊')
            face = self.EMOTION_FACES.get(emotion, ':-|')
            
            # Title: Emotion with emoji
            emotion_text = f"{emoji} {emotion}"
            draw.text((5, 0), emotion_text, fill=1)
            
            # Face representation
            draw.text((5, 12), face, fill=1)
            
            # Response text (wrapped)
            wrapped_text = self._wrap_text(response_text, max_width=20)
            y_offset = 25
            for line in wrapped_text[:2]:  # Max 2 lines due to space
                draw.text((5, y_offset), line, fill=1)
                y_offset += 10
            
            # Confidence bar at bottom
            bar_width = int((self.width - 10) * confidence)
            draw.rectangle((5, 55, 5 + bar_width, 62), outline=1, fill=1)
            draw.text((5, 55 - 5), f"{confidence:.0%}", fill=1)
            
            # Display image
            self.device.image(image)
            self.device.show()
        
        except Exception as e:
            print(f"[ERROR] Failed to update OLED display: {str(e)}")
    
    def show_status(self, status_text: str, icon: str = "-"):
        """
        Show status message on OLED
        
        Args:
            status_text: Status message to display
            icon: Status icon
        """
        if self.debug or self.device is None:
            print(f"[{icon}] {status_text}")
            return
        
        try:
            image = self.Image.new('1', (self.width, self.height))
            draw = self.ImageDraw.Draw(image)
            draw.rectangle((0, 0, self.width, self.height), outline=0, fill=0)
            
            display_text = f"{icon} {status_text}"
            draw.text((10, 28), display_text, fill=1)
            
            self.device.image(image)
            self.device.show()
        except Exception as e:
            print(f"[ERROR] Failed to show status: {str(e)}")
    
    def clear(self):
        """Clear OLED display"""
        if self.device is None:
            print("[DISPLAY] Cleared")
            return
        
        try:
            self.device.fill(0)
            self.device.show()
        except Exception as e:
            print(f"[ERROR] Failed to clear display: {str(e)}")
    
    @staticmethod
    def _wrap_text(text: str, max_width: int = 20) -> list:
        """
        Wrap text to fit display width
        
        Args:
            text: Text to wrap
            max_width: Max characters per line
            
        Returns:
            List of wrapped lines
        """
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            if len(current_line) + len(word) + 1 <= max_width:
                current_line += " " + word if current_line else word
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        
        if current_line:
            lines.append(current_line)
        
        return lines


# Test function
if __name__ == "__main__":
    display = OLEDDisplay(debug=True)
    
    # Test happy emotion
    display.show_emotion_response('Happy', 'You look great! Keep smiling!', 0.95)
    
    # Test sad emotion
    display.show_emotion_response('Sad', "Don't be sad! You are amazing!", 0.87)
    
    # Test status
    display.show_status("Listening...", "o")
    
    display.clear()

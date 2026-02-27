"""
Raspberry Pi OLED Display Control
Controls SSD1306 128x32 OLED display via I2C
"""

import board
import busio
import adafruit_ssd1306
from PIL import Image, ImageDraw, ImageFont
import time


class OLEDDisplay:
    def __init__(self, i2c_address=0x3C, width=128, height=32):
        """
        Initialize OLED display
        Args:
            i2c_address: I2C address of the display
            width: Display width in pixels
            height: Display height in pixels
        """
        try:
            # Initialize I2C
            i2c = busio.I2C(board.SCL, board.SDA)
            
            # Initialize display
            self.display = adafruit_ssd1306.Adafruit_SSD1306_I2C(
                width, height, i2c, addr=i2c_address
            )
            
            self.width = width
            self.height = height
            
            # Create image for drawing
            self.image = Image.new('1', (self.width, self.height))
            self.draw = ImageDraw.Draw(self.image)
            
            # Try to load font
            try:
                self.font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 10)
                self.font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 12)
            except:
                # Fallback to default font
                self.font = ImageFont.load_default()
                self.font_large = self.font
            
            self.display.begin()
            print("✓ OLED Display initialized")
        except Exception as e:
            print(f"✗ Error initializing OLED: {e}")
            self.display = None
    
    def clear(self):
        """Clear the display"""
        if self.display:
            self.image.paste(0, (0, 0, self.width, self.height))
    
    def display_emotion(self, emotion, confidence):
        """
        Display emotion and confidence on OLED
        Args:
            emotion: Emotion label
            confidence: Confidence score (0-1)
        """
        if not self.display:
            return
        
        self.clear()
        
        # Emoji mapping
        emoji_map = {
            'Angry': '😠',
            'Disgust': '🤢',
            'Fear': '😨',
            'Happy': '😊',
            'Neutral': '😐',
            'Sad': '😢',
            'Surprise': '😲'
        }
        
        emoji = emoji_map.get(emotion, emotion)
        
        # Draw emotion
        self.draw.text((0, 0), f"Emotion: {emotion}", font=self.font_large, fill=1)
        
        # Draw confidence bar
        bar_width = int((self.width - 10) * confidence)
        self.draw.rectangle([(5, 20), (5 + bar_width, 28)], outline=1, fill=1)
        self.draw.rectangle([(5, 20), (self.width - 5, 28)], outline=1)
        
        # Draw percentage
        percent_text = f"{confidence*100:.1f}%"
        self.draw.text((self.width - 40, 0), percent_text, font=self.font, fill=1)
        
        self.display.image(self.image)
        self.display.show()
    
    def display_status(self, status_text, value_text=""):
        """
        Display custom status text
        Args:
            status_text: Main status text
            value_text: Additional value text
        """
        if not self.display:
            return
        
        self.clear()
        
        self.draw.text((0, 0), status_text[:20], font=self.font_large, fill=1)
        if value_text:
            self.draw.text((0, 16), str(value_text)[:20], font=self.font, fill=1)
        
        self.display.image(self.image)
        self.display.show()
    
    def display_message(self, line1="", line2="", line3="", line4=""):
        """
        Display multi-line message
        Args:
            line1-4: Text for each line
        """
        if not self.display:
            return
        
        self.clear()
        
        y_pos = 0
        for line in [line1, line2, line3, line4]:
            if line:
                self.draw.text((0, y_pos), str(line)[:21], font=self.font, fill=1)
            y_pos += 8
        
        self.display.image(self.image)
        self.display.show()
    
    def display_progress(self, title, progress):
        """
        Display progress bar
        Args:
            title: Title text
            progress: Progress value (0-100)
        """
        if not self.display:
            return
        
        self.clear()
        
        self.draw.text((0, 0), title, font=self.font_large, fill=1)
        
        # Progress bar
        bar_width = int((self.width - 10) * (progress / 100))
        self.draw.rectangle([(5, 16), (5 + bar_width, 24)], outline=1, fill=1)
        self.draw.rectangle([(5, 16), (self.width - 5, 24)], outline=1)
        
        # Percentage
        self.draw.text((self.width - 30, 26), f"{progress}%", font=self.font, fill=1)
        
        self.display.image(self.image)
        self.display.show()
    
    def show_shutdown_message(self):
        """Display shutdown message"""
        self.display_message("System", "Shutting Down", "Please Wait...")
        time.sleep(2)
        self.display.fill(0)
        self.display.show()


# Example usage
if __name__ == "__main__":
    display = OLEDDisplay()
    
    # Test emotion display
    emotions = ['Happy', 'Sad', 'Angry', 'Neutral']
    for emotion in emotions:
        display.display_emotion(emotion, 0.85)
        time.sleep(2)
    
    # Test status
    display.display_status("Status:", "Ready")
    time.sleep(2)
    
    # Test message
    display.display_message("Line 1", "Line 2", "Line 3", "Line 4")
    time.sleep(2)
    
    # Test progress
    for i in range(0, 101, 10):
        display.display_progress("Processing", i)
        time.sleep(0.5)
    
    # Clear
    display.clear()

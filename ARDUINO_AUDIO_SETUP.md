# Arduino Audio Speaker Integration Guide

## Overview
Connect a speaker to Arduino to play text-to-speech audio responses for emotion-aware communication.

## Hardware Options (Best to Most Complex)

### **Option 1: DFPlayer Mini (RECOMMENDED) ⭐**
- **Cost**: $10-15 USD
- **Ease**: Very Easy
- **Features**: Play MP3/WAV files from microSD card
- **Pros**:
  - No additional coding complexity
  - High-quality audio
  - Small form factor
  - Works perfectly with Arduino Uno
  - Supports file system on microSD card
- **Cons**: Requires microSD card

**Wiring (DFPlayer Mini to Arduino Uno)**:
```
DFPlayer Mini -> Arduino Uno
VCC (Pin 1)     -> 5V
GND (Pin 2)     -> GND
TX (Pin 3)      -> RX0 (Pin 0) via voltage divider (1K + 2K resistor)
RX (Pin 4)      -> TX1 (Pin 1)
GP (Pin 8)      -> GND
DIN (Pin 6)     -> Left speaker
GND (Pin 7)     -> Right speaker (or both to GND)
```

Speaker: 8Ω 0.5W or higher (connected to DIN + GND)

---

### **Option 2: VS1053 Codec Board**
- **Cost**: $15-25 USD
- **Ease**: Medium
- **Features**: Professional audio codec, supports multiple formats
- **Connection**: SPI to Arduino
- **Best for**: Higher quality, streaming audio

---

### **Option 3: I2S Audio DAC + Speaker**
- **Cost**: $5-10 USD
- **Ease**: Medium-Hard
- **Hardware**: PCM5102A DAC + amplifier
- **Best for**: Custom audio applications

---

### **Option 4: Simple Buzzer**
- **Cost**: $1-2 USD
- **Ease**: Very Easy
- **Limitation**: Only beep tones, not realistic speech

---

## Recommended Setup: DFPlayer Mini

### Hardware Needed
1. **DFPlayer Mini Module** (~$12)
2. **Speaker** - 8Ω 0.5W-2W (or 16Ω speakers in parallel)
3. **microSD Card** (1-32GB)
4. **Wiring** - Jumper wires, resistors (1K, 2K dropdown)
5. **USB Card Reader** (to copy MP3 files)

### Step 1: Prepare microSD Card
1. Format microSD card as **FAT32**
2. Create folder structure:
   ```
   /mp3/
       001_happy.mp3
       002_sad.mp3
       003_angry.mp3
       004_surprise.mp3
       005_fear.mp3
       006_disgust.mp3
       007_neutral.mp3
   ```
3. Copy emotion-specific MP3 files to `/mp3/`
4. Insert into DFPlayer Mini

### Step 2: Wire DFPlayer Mini to Arduino

```
DFPlayer Mini Pin Layout (Top view):
┌─────────────────────┐
│ 1(VCC)│  2(GND)│    │
│ 3(TX) │ 4(RX)  │    │
│ 5(??) │ 6(DIN) │    │
│ 7(GND)│ 8(GP)  │    │
└─────────────────────┘
```

**Connection Diagram**:
```
DFPlayer Mini → Arduino Uno
────────────────────────────
VCC          → 5V (Pin A5)
GND          → GND
RX (Pin 4)   → TX1 (Pin 1) - UART Serial1
TX (Pin 3)   → RX0 (Pin 0) via Voltage Divider:
              - 1K resistor between TX and RX0
              - 2K resistor between RX0 and GND
              - Connect DFPlayer TX between 1K and 2K
DIN (Pin 6)  → Speaker Left (+)
GND (Pin 7)  → Speaker Right (-) / GND

Speaker: 8Ω 0.5W (or higher)
```

**Voltage Divider (Important!)**:
```
DFPlayer TX (3.3V) ---[1KΩ]---┬--- Arduino RX0 (5V tolerant)
                               |
                            [2KΩ]
                               |
                              GND
```
This protects DFPlayer from Arduino's 5V signal.

### Step 3: Arduino Code (emotion_audio_oled.ino)

```cpp
#include <DFRobotDFPlayerMini.h>
#include <SoftwareSerial.h>
#include <Wire.h>
#include <Adafruit_SSD1306.h>

// OLED Setup
#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

// DFPlayer Setup
SoftwareSerial mySoftwareSerial(10, 11); // RX, TX
DFRobotDFPlayerMini myDFPlayer;

// Variables
String currentEmotion = "";
String currentResponse = "";
int displayScrollPosition = 0;

void setup() {
  Serial.begin(9600);
  mySoftwareSerial.begin(9600); // DFPlayer serial
  
  // Initialize OLED
  if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    Serial.println("OLED not found!");
    while (1);
  }
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.println("Initializing...");
  display.display();
  
  // Initialize DFPlayer
  Serial.println("Initializing DFPlayer...");
  if (!myDFPlayer.begin(mySoftwareSerial)) {
    Serial.println("DFPlayer not found!");
    while (1);
  }
  
  // DFPlayer settings
  myDFPlayer.setTimeOut(500);
  myDFPlayer.volume(30); // 0-30
  myDFPlayer.enableDAC(); // Enable audio output
  
  Serial.println("System ready!");
}

void loop() {
  // Check for serial input from Python (same format as before)
  if (Serial.available()) {
    String message = Serial.readStringUntil('\n');
    message.trim();
    
    if (message.startsWith("EMOTION:")) {
      parseEmotionMessage(message);
    }
  }
}

void parseEmotionMessage(String message) {
  // Parse: "EMOTION:Happy|RESPONSE:You are awesome!"
  int emotionEnd = message.indexOf('|');
  String emotionPart = message.substring(8, emotionEnd);
  String responsePart = message.substring(emotionEnd + 10);
  
  currentEmotion = emotionPart;
  currentResponse = responsePart;
  
  Serial.println("[OK] Received: " + currentEmotion);
  
  // Play audio file based on emotion
  playEmotionAudio(currentEmotion);
  
  // Update OLED display
  updateDisplay();
}

void playEmotionAudio(String emotion) {
  int fileNumber = 0;
  
  if (emotion == "Happy") fileNumber = 1;
  else if (emotion == "Sad") fileNumber = 2;
  else if (emotion == "Angry") fileNumber = 3;
  else if (emotion == "Surprise") fileNumber = 4;
  else if (emotion == "Fear") fileNumber = 5;
  else if (emotion == "Disgust") fileNumber = 6;
  else fileNumber = 7; // Neutral
  
  Serial.println("Playing audio file: " + String(fileNumber));
  
  // Stop any currently playing audio
  myDFPlayer.stop();
  delay(100);
  
  // Play emotion-specific audio
  myDFPlayer.playFileNum(fileNumber);
  
  Serial.println("[OK] Audio playing: " + emotion);
}

void updateDisplay() {
  display.clearDisplay();
  
  // Title
  display.setTextSize(2);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(0, 0);
  display.println("[EMOTION BOT]");
  
  // Emotion face
  drawEmotionFace(currentEmotion);
  
  // Emotion label
  display.setTextSize(1);
  display.setCursor(0, 48);
  display.println("Mood: " + currentEmotion);
  
  // Response text (scrolling)
  display.setCursor(0, 55);
  display.println(currentResponse.substring(0, 20) + "...");
  
  display.display();
}

void drawEmotionFace(String emotion) {
  int cx = 100, cy = 25;
  int r = 15;
  
  if (emotion == "Happy") {
    display.drawCircle(cx, cy, r, SSD1306_WHITE);
    display.fillCircle(cx - 5, cy - 5, 2, SSD1306_WHITE);
    display.fillCircle(cx + 5, cy - 5, 2, SSD1306_WHITE);
    display.drawLine(cx - 8, cy + 3, cx + 8, cy + 3, SSD1306_WHITE);
  }
  else if (emotion == "Sad") {
    display.drawCircle(cx, cy, r, SSD1306_WHITE);
    display.fillCircle(cx - 5, cy - 5, 2, SSD1306_WHITE);
    display.fillCircle(cx + 5, cy - 5, 2, SSD1306_WHITE);
    display.drawLine(cx - 8, cy + 3, cx, cy + 8, SSD1306_WHITE);
    display.drawLine(cx, cy + 8, cx + 8, cy + 3, SSD1306_WHITE);
  }
  // ... other emotions
}
```

### Step 4: Python Integration
Update your `speech_processor.py` to save audio files instead of playing directly:

```python
def text_to_speech(self, text: str, emotion: str = "neutral"):
    """Convert text to speech and save as MP3 for Arduino"""
    if self.tts_engine is None:
        return False
    
    try:
        # Map emotion to DFPlayer file number
        emotion_files = {
            'happy': 'emotion_happy.mp3',
            'sad': 'emotion_sad.mp3',
            'angry': 'emotion_angry.mp3',
            'surprise': 'emotion_surprise.mp3',
            'fear': 'emotion_fear.mp3',
            'disgust': 'emotion_disgust.mp3',
            'neutral': 'emotion_neutral.mp3'
        }
        
        filename = emotion_files.get(emotion.lower(), 'emotion_neutral.mp3')
        output_path = f'arduino_audio/{filename}'
        
        # Save as MP3 for DFPlayer
        self.tts_engine.save_to_file(text, output_path)
        self.tts_engine.runAndWait()
        
        print(f"[OK] Audio saved: {output_path}")
        return True
        
    except Exception as e:
        print(f"[WARNING] TTS save failed: {e}")
        return False
```

### Step 5: Create MP3 Files for DFPlayer

Convert your Python TTS to MP3 files:
```bash
# Windows: Install ffmpeg
choco install ffmpeg

# Convert WAV to MP3
ffmpeg -i emotion_happy.wav emotion_happy.mp3
ffmpeg -i emotion_sad.wav emotion_sad.mp3
```

Or use online conversion tools to convert pre-recorded emotion responses.

### Step 6: Copy MP3s to microSD Card

1. Connect microSD card to USB reader
2. Create `/mp3/` folder on microSD
3. Copy MP3 files:
   - `/mp3/001_happy.mp3`
   - `/mp3/002_sad.mp3`
   - `/mp3/003_angry.mp3`
   - etc.
4. Eject safely
5. Insert into DFPlayer Mini

---

## Final System Architecture

```
Flask Server (Windows)
     ↓
OpenAI Text-to-Speech (pre-recorded MP3s)
     ↓
Arduino Serial (emotion + response)
     ├→ OLED Display (emotion face + text)
     └→ DFPlayer Mini → Speaker
         (plays emotion-specific audio)
```

---

## Testing Checklist

- [ ] DFPlayer Mini lights up (red LED when powered)
- [ ] microSD card recognized (check serial output)
- [ ] Speaker produces sound on startup
- [ ] Arduino recognizes emotion messages
- [ ] OLED displays emotion + response
- [ ] Speaker plays audio for happy emotion
- [ ] Speaker plays audio for sad emotion
- [ ] All 7 emotions have corresponding audio

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| No sound from speaker | Check speaker wiring, increase DFPlayer volume (0-30) |
| DFPlayer not found | Check serial connections, verify baud rate (9600) |
| Corrupted microSD files | Re-copy MP3 files, ensure FAT32 format |
| Audio cuts off early | Increase timeout in code |
| Wrong emotion audio plays | Check file numbering in `/mp3/` folder |

---

## Cost Breakdown

| Item | Cost |
|------|------|
| DFPlayer Mini | $12 |
| Speaker (8Ω 0.5W) | $3-5 |
| microSD Card (32GB) | $5 |
| Resistors | $1 |
| **Total** | **~$20-25** |

---

## Alternative: Simple Buzzer (Free/Cheap)

If you want quick audio feedback without MP3s:

```cpp
#define BUZZER 9

void playTone(int frequency, int duration) {
  tone(9, frequency, duration);
}

// In loop:
if (emotion == "Happy") {
  playTone(1000, 100); // 1kHz beep
  delay(100);
  playTone(1200, 100);
}
```

This gives simple beep feedback for each emotion without needing hardware audio.

---

## Next Steps

1. **Order DFPlayer Mini** (~$12 with speaker)
2. **Wire to Arduino Uno**
3. **Record or find 7 emotion-specific audio files**
4. **Copy to microSD card**
5. **Upload Arduino sketch**
6. **Update Python to send audio commands**
7. **Test with Flask UI**

Ready to set this up? I can help with:
- The Arduino sketch modifications
- Python code for MP3 file handling
- Creating test audio files
- Complete wiring diagram with photos

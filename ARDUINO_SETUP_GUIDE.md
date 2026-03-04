# Arduino + OLED Display Setup for Emotion Awareness Bot

## Hardware Requirements

- **Arduino Uno** (or compatible)
- **SSD1306 128x64 I2C OLED Display**
- **USB Micro Cable** (for programming and power)
- **4 DuPont Jumper Wires** (for I2C connection)

---

## Wiring Diagram

### SSD1306 OLED (I2C) to Arduino Uno

```
OLED Pin          Arduino Pin
----------------------
VCC       ------>  5V
GND       ------>  GND  
SDA       ------>  A4 (SDA)
SCL       ------>  A5 (SCL)
```

**Visual representation:**
```
5V  -----[OLED VCC]
GND -----[OLED GND]
A4  -----[OLED SDA]
A5  -----[OLED SCL]
```

---

## Arduino Setup Steps

### Step 1: Install Arduino IDE
- Download from: https://www.arduino.cc/en/software
- Install the IDE

### Step 2: Install Required Libraries

In Arduino IDE:
1. Go to **Sketch → Include Library → Manage Libraries**
2. Search and install:
   - **Adafruit SSD1306** (by Adafruit)
   - **Adafruit GFX Library** (by Adafruit)
   - **Wire** (built-in, usually pre-installed)

### Step 3: Upload the Sketch

1. Copy `emotion_oled_display.ino` to your Arduino sketches folder
2. Open the sketch in Arduino IDE
3. Select **Tools → Board → Arduino Uno**
4. Select **Tools → Port → COMx** (find your Arduino port)
5. Click **Upload** (⬆️ button)
6. Wait for "Done uploading" message

### Step 4: Verify Connection

- Open **Tools → Serial Monitor**
- Set baud rate to **9600**
- Should show Arduino initialization message

---

## Python Setup

### Install pyserial

```bash
pip install pyserial
```

### Update .env (Optional - Advanced)

Add to `.env` if you want to specify Arduino port explicitly:
```
ARDUINO_PORT=COM3
```

(Replace COM3 with your Arduino port)

---

## How It Works

1. **Flask Server** detects emotion + generates AI response
2. **Flask** sends to Arduino via USB serial: `EMOTION:Happy|RESPONSE:Your AI response text`
3. **Arduino** receives and parses the message
4. **OLED Display** shows emotion emoji/face + AI response text

---

## Testing

### Test 1: Arduino Connection
```bash
# Run in Python terminal (Windows)
python
>>> import serial
>>> ports = [p.device for p in serial.tools.list_ports.comports()]
>>> print(ports)
```

Should show your Arduino port (e.g., `['COM3']`)

### Test 2: Send Test Message
```bash
# In Python
from backend.arduino_serial_handler import ArduinoSerialHandler

handler = ArduinoSerialHandler(port='COM3')  # Replace with your port
handler.send_emotion('Happy', 'This is a test message!')
```

You should see the emotion and text on the OLED display.

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "Port not found" | Check Arduino is plugged in, try different COM ports |
| OLED stays blank | Check I2C wiring (SDA=A4, SCL=A5), ensure both VCC and GND |
| Text is cut off | Text auto-wraps; reduce response length if needed |
| Arduino not responding | Re-upload sketch, verify baud rate is 9600 |
| Display shows garbage | Verify OLED I2C address (usually 0x3C), check wire connections |

---

## OLED I2C Address

Default: `0x3C` (standard for SSD1306)

If your OLED is at a different address, modify in sketch:
```cpp
#define OLED_I2C_ADDRESS 0x3D  // Change if needed
```

Then in `Wire.begin()`:
```cpp
display.begin(OLED_I2C_ADDRESS, OLED_RESET)
```

---

## Emotion Faces (ASCII Art)

```
Happy      :-)
Sad        :-(
Angry      >:-(
Neutral    :-|
Fear       :O
Surprise   :O
Disgust    :-P
```

---

## Serial Protocol

**Message Format:**
```
EMOTION:EmotionLabel|RESPONSE:AI response text\n
```

**Example:**
```
EMOTION:Happy|RESPONSE:That's wonderful! I'm glad you're happy!\n
```

**Maximum response length:** 150 characters

---

## Notes

- Arduino runs at **9600 baud** (match this in Python)
- OLED refreshes whenever new emotion is received
- System continues working even if Arduino is disconnected
- Check Windows Device Manager → Ports to find Arduino COM port

---

## Next Steps

1. Wire OLED to Arduino (see diagram above)
2. Upload `emotion_oled_display.ino` sketch
3. Install `pyserial` on your Python system
4. Run Flask server - it will auto-detect and connect to Arduino
5. Start emotion detection - OLED updates with each emotion!

Happy robotics! 🤖

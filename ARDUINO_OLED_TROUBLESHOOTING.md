# Arduino OLED Troubleshooting Guide

## Step 1: Check OLED I2C Address

Upload this sketch to Arduino to scan for I2C devices:

```cpp
#include <Wire.h>

void setup() {
  Serial.begin(9600);
  Serial.println("\nI2C Scanner");
  Serial.println("Scanning for I2C devices...\n");
}

void loop() {
  byte error, address;
  int nDevices;

  Serial.println("Scanning...");

  nDevices = 0;
  for(address = 1; address < 127; address++) {
    Wire.beginTransmission(address);
    error = Wire.endTransmission();

    if (error == 0) {
      Serial.print("I2C device found at address 0x");
      if (address<16) {
        Serial.print("0");
      }
      Serial.print(address,HEX);
      Serial.println(" !");
      nDevices++;
    }
    else if (error==4) {
      Serial.print("Unknow error at address 0x");
      if (address<16) {
        Serial.print("0");
      }
      Serial.println(address,HEX);
    }
  }
  if (nDevices == 0)
    Serial.println("No I2C devices found\n");
  else
    Serial.println("done\n");

  delay(5000); // wait 5 seconds for next scan
}
```

**Expected Output**: Should find device at `0x3C` or `0x3D`

---

## Step 2: Test OLED with Simple Display

Upload this to confirm OLED works:

```cpp
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1

// Change 0x3C to 0x3D if scan found device there
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

void setup() {
  Serial.begin(9600);
  
  if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    Serial.println("OLED allocation failed");
    while(1);
  }
  
  display.clearDisplay();
  display.setTextSize(2);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(0, 0);
  display.println("OLED");
  display.println("Works!");
  display.display();
  
  Serial.println("OLED initialized successfully!");
}

void loop() {
  delay(1000);
}
```

If this works, the OLED is fine and the issue is with the serial parsing.

---

## Step 3: Upload the Debug Version

If OLED test passes:

1. **Upload** `emotion_oled_display_debug.ino` to Arduino
2. **Open Serial Monitor** (Tools → Serial Monitor)
3. **Set baud rate to 9600**
4. **Go back to Windows and say something** to trigger emotion detection
5. **Watch Serial Monitor** - should show:
   ```
   Serial char: 69 = 'E'
   Serial char: 77 = 'M'
   ...
   Full message received: EMOTION:Happy|RESPONSE:You are awesome!
   --- Processing emotion message ---
   [OK] Emotion: Happy
   [OK] Response: You are awesome!
   ```

### What if you see nothing?

**Issue**: Serial data not arriving from Windows

**Solutions**:
- [ ] Close Flask server (stop `python run.py`)
- [ ] Wait 3 seconds
- [ ] Start Flask again
- [ ] Try emotion detection again
- [ ] Check Arduino port in Device Manager (should be COM11)

---

## Step 4: Common Issues & Fixes

| Issue | Diagnosis | Fix |
|-------|-----------|-----|
| **OLED shows nothing** | OLED not initialized | Check I2C address (0x3C or 0x3D) |
| **Serial Monitor is empty** | No serial communication | Check USB cable, Arduino port |
| **Arduino IDE SerialMonitor lags** | Too much data | Unplug Arduino, plug back in |
| **"EMOTION BOT Initializing" stays on screen** | Stuck in loop, no messages arriving | Check Flask is running and sending data |
| **Emotion/Response shows but wrong values** | Parsing error | Try debug sketch to see raw data |
| **Scrolling text doesn't move** | updateDisplay() not being called | Check loop() function is working |

---

## Step 5: Complete Working Flowchart

```
Windows Flask Server (Detecting Emotion)
         ↓
    Python sends: "EMOTION:Happy|RESPONSE:You are great!\n"
         ↓
    Arduino receives via COM11 serial
         ↓
    Serial.available() triggers
         ↓
    inputBuffer builds character by character
         ↓
    '\n' received → processEmotion() called
         ↓
    Parse EMOTION: and RESPONSE: sections
         ↓
    Set currentEmotion and currentResponse
         ↓
    loop() calls updateDisplay()
         ↓
    drawFace() draws emotion
         ↓
    scrollText() shows response
         ↓
    OLED displays on screen!
```

---

## Recommended Next Steps

### Option A: Quick Fix
1. Upload `emotion_oled_display_debug.ino`
2. Open Serial Monitor at 9600 baud
3. Trigger emotion in Flask
4. Watch Serial Monitor output
5. Share what you see

### Option B: Complete Restart
1. Run diagnostic sketch to find I2C address
2. Run OLED test to confirm hardware
3. Upload debug version
4. Test with Flask

---

## Questions to Help Diagnose

When you're ready, tell me:

1. **Is the Arduino LED blinking/lighting up when connected?**
   - If no → Power issue
   - If yes → Arduino is alive ✓

2. **Does Arduino IDE Serial Monitor show "[OK] OLED initialized" message?**
   - If yes → Sketch uploading correctly ✓
   - If no → Sketch upload issue

3. **When you trigger emotion detection (speak in Flask), does Serial Monitor show incoming data?**
   - If yes → Serial communication working ✓
   - If no → Check COM port in `arduino_serial_handler.py`

4. **Which OLED do you have?**
   - 128x64 OLED display?
   - Address: 0x3C or 0x3D?

---

## Files Created for Troubleshooting

| File | Purpose |
|------|---------|
| `serial_diagnostic.ino` | Show raw serial data received |
| `emotion_oled_display_debug.ino` | Enhanced with serial debug output |
| `test_arduino_serial.py` | Sends test messages from Windows |

---

## If All Else Fails

Reset everything:
1. Unplug Arduino USB cable
2. Wait 5 seconds
3. Plug back in
4. Arduino IDE: Tools → Board → Arduino Uno
5. Tools → Port → COM11
6. Sketch → Upload
7. Tools → Serial Monitor (9600 baud)
8. Restart Flask: `python run.py`
9. Try again


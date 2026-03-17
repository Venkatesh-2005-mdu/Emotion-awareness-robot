/*
  OLED Serial Receiver Test
  
  This sketch tests the OLED with hardcoded data first,
  then tests receiving serial data from Python.
  
  Hardware:
  - Arduino Uno
  - SSD1306 128x64 I2C OLED (address 0x3C)
  - USB serial connection
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

// Serial buffer
String inputBuffer = "";
String currentEmotion = "Happy";
String currentResponse = "Testing OLED display with hardcoded data!";

// Scrolling
int scrollX = SCREEN_WIDTH;
unsigned long lastScrollTime = 0;
const int scrollSpeed = 25;

// Test mode - shows initial hardcoded data
bool testMode = true;
unsigned long testModeTime = 0;

void setup() {
  Serial.begin(9600);
  delay(500);
  
  Serial.println("\n\n===== OLED SERIAL TEST =====");
  Serial.println("Initializing OLED...");

  if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    Serial.println("ERROR: OLED not found at address 0x3C!");
    Serial.println("Trying address 0x3D...");
    if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3D)) {
      Serial.println("ERROR: OLED not found at any address!");
      while (1);
    }
  }

  Serial.println("[OK] OLED initialized");
  Serial.println("\nDisplaying test data for 5 seconds...");
  Serial.println("After that, send messages in this format:");
  Serial.println("EMOTION:Happy|RESPONSE:Your response text here\n");

  testModeTime = millis();
}

void loop() {
  // Check if test mode should end (after 5 seconds)
  if (testMode && (millis() - testModeTime) > 5000) {
    testMode = false;
    Serial.println("\n[OK] Test mode ended. Ready for serial input.");
    Serial.println("Waiting for messages...\n");
  }

  // In test mode, show hardcoded data
  if (testMode) {
    currentEmotion = "Happy";
    currentResponse = "Testing display! This proves OLED works!";
  }
  // Otherwise, read serial data
  else {
    readSerialData();
  }

  // Update display
  updateDisplay();
  
  delay(50);
}

void readSerialData() {
  if (Serial.available() > 0) {
    char inChar = Serial.read();

    // Debug: show what we received
    if (inChar == '\n') {
      Serial.println("\n=== MESSAGE RECEIVED ===");
      Serial.print("Length: ");
      Serial.println(inputBuffer.length());
      Serial.print("Content: [");
      Serial.print(inputBuffer);
      Serial.println("]");

      // Try to parse
      if (inputBuffer.indexOf("EMOTION:") != -1) {
        parseMessage(inputBuffer);
      } else {
        Serial.println("[ERROR] Message missing EMOTION: prefix");
      }

      Serial.println("======================\n");
      inputBuffer = "";
      scrollX = SCREEN_WIDTH; // reset scroll
    } 
    else if (inChar != '\r') {
      inputBuffer += inChar;
      Serial.print(inChar); // Echo back for debugging
    }
  }
}

void parseMessage(String message) {
  // Extract emotion
  int emotionIdx = message.indexOf("EMOTION:");
  int emotionStart = emotionIdx + 8;
  int emotionEnd = message.indexOf("|", emotionStart);
  
  if (emotionEnd == -1) {
    emotionEnd = message.length();
  }
  
  currentEmotion = message.substring(emotionStart, emotionEnd);
  currentEmotion.trim();

  // Extract response
  int responseIdx = message.indexOf("RESPONSE:");
  if (responseIdx != -1) {
    int responseStart = responseIdx + 9;
    currentResponse = message.substring(responseStart);
    currentResponse.trim();
  }

  Serial.print("[OK] Parsed Emotion: ");
  Serial.println(currentEmotion);
  Serial.print("[OK] Parsed Response: ");
  Serial.println(currentResponse);
}

void updateDisplay() {
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);

  // Title
  display.setCursor(28, 0);
  display.println("EMOTION BOT");

  // Draw simple face
  drawSimpleFace(currentEmotion);

  // Emotion label
  display.setCursor(0, 42);
  display.print("Mood: ");
  display.println(currentEmotion);

  // Scrolling text
  scrollText();

  display.display();
}

void drawSimpleFace(String emotion) {
  int x = 64, y = 22;
  int r = 15;
  
  // Face circle
  display.drawCircle(x, y, r, SSD1306_WHITE);

  // Eyes
  display.fillCircle(x - 5, y - 4, 2, SSD1306_WHITE);
  display.fillCircle(x + 5, y - 4, 2, SSD1306_WHITE);

  // Mouth based on emotion
  int mouthY = y + 6;
  
  if (emotion == "Happy") {
    // Smile
    display.drawLine(x - 6, mouthY, x - 3, mouthY + 3, SSD1306_WHITE);
    display.drawLine(x - 3, mouthY + 3, x + 3, mouthY + 3, SSD1306_WHITE);
    display.drawLine(x + 3, mouthY + 3, x + 6, mouthY, SSD1306_WHITE);
  } 
  else if (emotion == "Sad") {
    // Frown
    display.drawLine(x - 6, mouthY - 2, x - 3, mouthY + 1, SSD1306_WHITE);
    display.drawLine(x - 3, mouthY + 1, x + 3, mouthY + 1, SSD1306_WHITE);
    display.drawLine(x + 3, mouthY + 1, x + 6, mouthY - 2, SSD1306_WHITE);
  }
  else {
    // Neutral - straight line
    display.drawLine(x - 6, mouthY, x + 6, mouthY, SSD1306_WHITE);
  }
}

void scrollText() {
  unsigned long currentTime = millis();
  
  if (currentTime - lastScrollTime >= scrollSpeed) {
    scrollX--;
    lastScrollTime = currentTime;
    
    if (scrollX < -80) {
      scrollX = SCREEN_WIDTH;
    }
  }

  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(scrollX, 54);
  display.println(currentResponse);
}

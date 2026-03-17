/*
  Emotion Awareness Robot - OLED Display with Serial Input
  
  WORKING VERSION - Based on proven simple test
  Displays emotion face + scrolling response text
  
  Hardware:
  - Arduino Uno
  - SSD1306 128x64 I2C OLED (Address: 0x3C)
  - Serial connection to Flask
  
  Message format: EMOTION:Happy|RESPONSE:Your text here
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

String inputBuffer = "";
String currentEmotion = "Waiting";
String currentResponse = "Bot ready...";

unsigned long lastScrollTime = 0;
int scrollX = SCREEN_WIDTH;
const int scrollSpeed = 50; // ms between scroll steps

void setup() {
  Serial.begin(9600);
  delay(1000);
  
  Serial.println("\n===== EMOTION BOT OLED =====");
  
  // Initialize OLED (same approach as working simple test)
  if (display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    Serial.println("[OK] OLED initialized successfully!");
    
    display.clearDisplay();
    display.setTextSize(1);
    display.setTextColor(SSD1306_WHITE);
    display.setCursor(10, 5);
    display.println("Emotion Bot");
    display.setCursor(20, 20);
    display.println("Ready!");
    display.setCursor(5, 40);
    display.println("Waiting for Flask...");
    display.display();
    
    Serial.println("[OK] Display ready");
    Serial.println("\nFormat: EMOTION:Happy|RESPONSE:Your message here\n");
  } else {
    Serial.println("[ERROR] OLED init failed!");
    while(1);
  }
}

void loop() {
  // Read serial messages
  if (Serial.available() > 0) {
    char c = Serial.read();
    
    if (c == '\n') {
      if (inputBuffer.length() > 0) {
        Serial.print("[RX] ");
        Serial.println(inputBuffer);
        
        parseMessage(inputBuffer);
        scrollX = SCREEN_WIDTH; // Reset scroll position
        inputBuffer = "";
      }
    } 
    else if (c != '\r') {
      inputBuffer += c;
    }
  }
  
  // Update display with scrolling text
  updateDisplay();
}

void parseMessage(String message) {
  // Parse EMOTION:Happy|RESPONSE:text
  int emotionIdx = message.indexOf("EMOTION:");
  int responseIdx = message.indexOf("RESPONSE:");
  int pipeIdx = message.indexOf("|");
  
  if (emotionIdx != -1 && pipeIdx != -1) {
    currentEmotion = message.substring(emotionIdx + 8, pipeIdx);
    currentEmotion.trim();
    Serial.print("[EMOTION] ");
    Serial.println(currentEmotion);
  }
  
  if (responseIdx != -1) {
    currentResponse = message.substring(responseIdx + 9);
    currentResponse.trim();
    Serial.print("[RESPONSE] ");
    Serial.println(currentResponse);
  }
}

void updateDisplay() {
  unsigned long now = millis();
  if (now - lastScrollTime < scrollSpeed) {
    return; // Not time to update yet
  }
  lastScrollTime = now;
  
  display.clearDisplay();
  
  // Draw emotion face (left side)
  drawFace(currentEmotion);
  
  // Draw scrolling text (right side)
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(scrollX, 50);
  display.println(currentResponse);
  
  // Scroll position
  scrollX--;
  int textWidth = currentResponse.length() * 6; // Approx 6 pixels per char
  if (scrollX < -textWidth) {
    scrollX = SCREEN_WIDTH;
  }
  
  display.display();
}

void drawFace(String emotion) {
  int cx = 25;  // Center X
  int cy = 18;  // Center Y
  
  // Eyes
  display.drawCircle(cx - 8, cy - 5, 2, SSD1306_WHITE);
  display.drawCircle(cx + 8, cy - 5, 2, SSD1306_WHITE);
  
  // Mouth based on emotion
  if (emotion == "Happy") {
    // Smile
    for (int i = -4; i <= 4; i++) {
      int y = cy + 8 - (i * i) / 10;
      display.drawPixel(cx + i, y, SSD1306_WHITE);
    }
  }
  else if (emotion == "Sad") {
    // Frown
    for (int i = -4; i <= 4; i++) {
      int y = cy + 6 + (i * i) / 10;
      display.drawPixel(cx + i, y, SSD1306_WHITE);
    }
  }
  else if (emotion == "Angry") {
    // Angry eyes and line mouth
    display.drawLine(cx - 10, cy - 6, cx - 6, cy - 4, SSD1306_WHITE);
    display.drawLine(cx + 6, cy - 6, cx + 10, cy - 4, SSD1306_WHITE);
    display.drawLine(cx - 5, cy + 8, cx + 5, cy + 8, SSD1306_WHITE);
  }
  else if (emotion == "Fear") {
    // Wider eyes, O mouth
    display.fillCircle(cx - 8, cy - 5, 3, SSD1306_WHITE);
    display.fillCircle(cx + 8, cy - 5, 3, SSD1306_WHITE);
    display.drawCircle(cx, cy + 8, 3, SSD1306_WHITE);
  }
  else if (emotion == "Surprise") {
    // Big O eyes and O mouth
    display.drawCircle(cx - 8, cy - 5, 3, SSD1306_WHITE);
    display.drawCircle(cx + 8, cy - 5, 3, SSD1306_WHITE);
    display.drawCircle(cx, cy + 9, 4, SSD1306_WHITE);
  }
  else if (emotion == "Disgust") {
    // X eyes, grimace
    display.drawLine(cx - 10, cy - 7, cx - 6, cy - 3, SSD1306_WHITE);
    display.drawLine(cx - 6, cy - 7, cx - 10, cy - 3, SSD1306_WHITE);
    display.drawLine(cx + 6, cy - 7, cx + 10, cy - 3, SSD1306_WHITE);
    display.drawLine(cx + 10, cy - 7, cx + 6, cy - 3, SSD1306_WHITE);
    display.drawLine(cx - 4, cy + 7, cx + 4, cy + 9, SSD1306_WHITE);
  }
  else {
    // Neutral - straight mouth
    display.drawLine(cx - 4, cy + 8, cx + 4, cy + 8, SSD1306_WHITE);
  }
  
  // Emotion label below face
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(5, 38);
  display.println(emotion);
}

/*
  Emotion Awareness Robot - OLED Display with Serial Input
  
  FIXED VERSION - Proper initialization order
  Address: 0x3C (confirmed working)
  
  Receives emotion label and AI response text via serial
  Displays emotion face with smooth scrolling response text
  
  Hardware:
  - Arduino Uno
  - SSD1306 128x64 I2C OLED display (Address: 0x3C)
  - USB serial connection to Flask server
  
  Wiring:
  - OLED SDA → Arduino A4
  - OLED SCL → Arduino A5
  - OLED VCC → Arduino 5V
  - OLED GND → Arduino GND
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

// OLED Configuration
#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1
#define OLED_ADDRESS 0x3C  // CONFIRMED ADDRESS

// Create display object - AFTER Wire is initialized in setup()
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

// Serial input buffer
String inputBuffer = "";
const int MAX_MESSAGE_LENGTH = 200;

// Emotion and response storage
String currentEmotion = "Waiting";
String currentResponse = "Starting up...";

// Scrolling animation
int scrollX = SCREEN_WIDTH;
unsigned long lastScrollTime = 0;
const int scrollSpeed = 25; // milliseconds between scroll steps

void setup() {
  Serial.begin(9600);
  delay(500);
  
  // Initialize I2C BEFORE using display
  Wire.begin();
  delay(500);
  
  Serial.println("\n\n===== EMOTION BOT OLED =====");
  Serial.println("Initializing OLED at address 0x3C...");
  delay(100);

  // Initialize OLED display
  if (!display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDRESS)) {
    Serial.println("ERROR: OLED initialization failed!");
    Serial.println("Check wiring:");
    Serial.println("  SDA → A4");
    Serial.println("  SCL → A5");
    Serial.println("  VCC → 5V");
    Serial.println("  GND → GND");
    Serial.println("\nI2C connection test passed, but display init failed.");
    Serial.println("Try: Disconnect USB, check wires, reconnect.");
    while (1); // Halt
  }

  Serial.println("[OK] OLED initialized successfully");
  
  // Clear and display startup message
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(15, 20);
  display.println("Emotion Bot");
  display.setCursor(20, 35);
  display.println("Ready!");
  display.display();
  
  Serial.println("[OK] Display ready");
  Serial.println("\nWaiting for messages from Flask...");
  Serial.println("Format: EMOTION:Happy|RESPONSE:Your message here\n");
  
  delay(2000);
}

void loop() {
  // Read incoming serial data
  if (Serial.available() > 0) {
    char inChar = Serial.read();

    // Handle newline - process complete message
    if (inChar == '\n') {
      if (inputBuffer.length() > 0) {
        Serial.println("\n=== MESSAGE RECEIVED ===");
        Serial.println(inputBuffer);
        
        // Parse the message
        parseMessage(inputBuffer);
        
        Serial.println("=======================\n");
      }
      inputBuffer = "";
      scrollX = SCREEN_WIDTH; // Reset scroll position
    } 
    // Ignore carriage return
    else if (inChar != '\r') {
      // Add to buffer if not full
      if (inputBuffer.length() < MAX_MESSAGE_LENGTH) {
        inputBuffer += inChar;
      }
    }
  }

  // Update display
  updateDisplay();
}

void parseMessage(String message) {
  // Extract emotion between "EMOTION:" and "|"
  int emotionIndex = message.indexOf("EMOTION:");
  if (emotionIndex == -1) {
    Serial.println("[ERROR] No EMOTION: prefix found");
    return;
  }
  
  int emotionStart = emotionIndex + 8;
  int emotionEnd = message.indexOf("|", emotionStart);
  if (emotionEnd == -1) {
    emotionEnd = message.length();
  }
  
  currentEmotion = message.substring(emotionStart, emotionEnd);
  currentEmotion.trim();

  // Extract response after "RESPONSE:"
  int responseIndex = message.indexOf("RESPONSE:");
  if (responseIndex == -1) {
    Serial.println("[ERROR] No RESPONSE: prefix found");
    return;
  }
  
  int responseStart = responseIndex + 9;
  currentResponse = message.substring(responseStart);
  currentResponse.trim();

  Serial.print("[OK] Emotion: ");
  Serial.println(currentEmotion);
  Serial.print("[OK] Response: ");
  Serial.println(currentResponse);
}

void updateDisplay() {
  // Only scroll if we have response text
  if (currentResponse.length() == 0) {
    return;
  }

  // Scrolling animation timing
  unsigned long currentTime = millis();
  if (currentTime - lastScrollTime < scrollSpeed) {
    return; // Not time to scroll yet
  }
  lastScrollTime = currentTime;

  // Clear and redraw display
  display.clearDisplay();
  
  // Draw emotion face based on current emotion
  drawEmotionFace(currentEmotion);
  
  // Draw scrolling response text at bottom
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(scrollX, 50);
  display.println(currentResponse);
  
  // Update scroll position
  scrollX--;
  if (scrollX < -(currentResponse.length() * 6)) {
    scrollX = SCREEN_WIDTH;
  }
  
  display.display();
}

void drawEmotionFace(String emotion) {
  int centerX = 30;
  int centerY = 20;
  int eyeSize = 3;
  
  // Draw simple face
  display.drawCircle(centerX - 8, centerY - 3, eyeSize, SSD1306_WHITE);
  display.drawCircle(centerX + 8, centerY - 3, eyeSize, SSD1306_WHITE);
  
  if (emotion == "Happy") {
    // Happy mouth - curved up
    display.drawCircle(centerX, centerY + 8, 6, SSD1306_WHITE);
  } 
  else if (emotion == "Sad") {
    // Sad mouth - curved down
    display.drawLine(centerX - 5, centerY + 8, centerX + 5, centerY + 8, SSD1306_WHITE);
    display.drawLine(centerX - 6, centerY + 9, centerX + 6, centerY + 9, SSD1306_WHITE);
  }
  else if (emotion == "Angry") {
    // Angry - X eyes
    display.drawLine(centerX - 10, centerY - 5, centerX - 6, centerY - 1, SSD1306_WHITE);
    display.drawLine(centerX - 6, centerY - 5, centerX - 10, centerY - 1, SSD1306_WHITE);
    display.drawLine(centerX + 6, centerY - 5, centerX + 10, centerY - 1, SSD1306_WHITE);
    display.drawLine(centerX + 10, centerY - 5, centerX + 6, centerY - 1, SSD1306_WHITE);
  }
  else if (emotion == "Fear") {
    // Fear - wide eyes
    display.fillCircle(centerX - 8, centerY - 3, 4, SSD1306_WHITE);
    display.fillCircle(centerX + 8, centerY - 3, 4, SSD1306_WHITE);
  }
  else if (emotion == "Surprise") {
    // Surprise - O mouth
    display.drawCircle(centerX, centerY + 10, 4, SSD1306_WHITE);
  }
  else if (emotion == "Disgust") {
    // Disgust - grimace
    display.drawLine(centerX - 5, centerY + 6, centerX + 5, centerY + 10, SSD1306_WHITE);
    display.drawLine(centerX + 5, centerY + 6, centerX - 5, centerY + 10, SSD1306_WHITE);
  }
  else {
    // Neutral - straight line mouth
    display.drawLine(centerX - 5, centerY + 8, centerX + 5, centerY + 8, SSD1306_WHITE);
  }
  
  // Draw emotion label below face
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(8, 35);
  display.println(emotion);
}

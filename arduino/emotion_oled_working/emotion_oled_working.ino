/*
  Emotion Awareness Robot - OLED Display with Serial Input
  
  FIXED v2 - Using local display object (like find_oled_address.ino)
  Address: 0x3C (confirmed working)
  
  Receives emotion label and AI response text via serial
  Displays emotion face with smooth scrolling response text
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

// OLED Configuration
#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1
#define OLED_ADDRESS 0x3C  // CONFIRMED ADDRESS

// Create display object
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
const int scrollSpeed = 25;

boolean displayInitialized = false;

void setup() {
  Serial.begin(9600);
  delay(1000);
  
  Serial.println("\n\n===== EMOTION BOT OLED =====");
  Serial.println("Starting I2C bus...");
  
  // Initialize I2C bus
  Wire.begin();
  delay(1000);  // Give I2C time to stabilize
  
  Serial.println("Attempting OLED initialization at address 0x3C...");
  delay(500);

  // Try to initialize OLED display
  if (display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDRESS)) {
    displayInitialized = true;
    Serial.println("[OK] OLED initialized successfully!");
    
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
  else {
    displayInitialized = false;
    Serial.println("ERROR: OLED initialization failed!");
    Serial.println("Possible causes:");
    Serial.println("  1. I2C address mismatch (should be 0x3C)");
    Serial.println("  2. Loose wiring");
    Serial.println("  3. Faulty OLED display");
    Serial.println("  4. OLED power issue");
    Serial.println("\nActions to try:");
    Serial.println("  - Disconnect USB");
    Serial.println("  - Check each wire connection");
    Serial.println("  - Reconnect USB");
    Serial.println("  - Upload i2c_connection_test.ino to verify I2C");
    Serial.println("  - Upload find_oled_address.ino to verify OLED works");
  }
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
      scrollX = SCREEN_WIDTH;
    } 
    // Ignore carriage return
    else if (inChar != '\r') {
      // Add to buffer if not full
      if (inputBuffer.length() < MAX_MESSAGE_LENGTH) {
        inputBuffer += inChar;
      }
    }
  }

  // Update display only if initialized
  if (displayInitialized) {
    updateDisplay();
  }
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
    return;
  }
  lastScrollTime = currentTime;

  // Clear and redraw display
  display.clearDisplay();
  
  // Draw emotion face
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
    display.drawCircle(centerX, centerY + 8, 6, SSD1306_WHITE);
  } 
  else if (emotion == "Sad") {
    display.drawLine(centerX - 5, centerY + 8, centerX + 5, centerY + 8, SSD1306_WHITE);
    display.drawLine(centerX - 6, centerY + 9, centerX + 6, centerY + 9, SSD1306_WHITE);
  }
  else if (emotion == "Angry") {
    display.drawLine(centerX - 10, centerY - 5, centerX - 6, centerY - 1, SSD1306_WHITE);
    display.drawLine(centerX - 6, centerY - 5, centerX - 10, centerY - 1, SSD1306_WHITE);
    display.drawLine(centerX + 6, centerY - 5, centerX + 10, centerY - 1, SSD1306_WHITE);
    display.drawLine(centerX + 10, centerY - 5, centerX + 6, centerY - 1, SSD1306_WHITE);
  }
  else if (emotion == "Fear") {
    display.fillCircle(centerX - 8, centerY - 3, 4, SSD1306_WHITE);
    display.fillCircle(centerX + 8, centerY - 3, 4, SSD1306_WHITE);
  }
  else if (emotion == "Surprise") {
    display.drawCircle(centerX, centerY + 10, 4, SSD1306_WHITE);
  }
  else if (emotion == "Disgust") {
    display.drawLine(centerX - 5, centerY + 6, centerX + 5, centerY + 10, SSD1306_WHITE);
    display.drawLine(centerX + 5, centerY + 6, centerX - 5, centerY + 10, SSD1306_WHITE);
  }
  else {
    display.drawLine(centerX - 5, centerY + 8, centerX + 5, centerY + 8, SSD1306_WHITE);
  }
  
  // Draw emotion label
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(8, 35);
  display.println(emotion);
}

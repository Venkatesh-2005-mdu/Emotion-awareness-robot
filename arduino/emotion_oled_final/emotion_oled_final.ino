/*
  Emotion Awareness Robot - OLED Display with Serial Input
  
  FINAL WORKING VERSION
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
  delay(1000);
  
  Serial.println("\n\n===== EMOTION BOT OLED =====");
  Serial.println("Initializing OLED at address 0x3C...");

  // Initialize OLED
  if (!display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDRESS)) {
    Serial.println("ERROR: OLED initialization failed!");
    Serial.println("Check wiring:");
    Serial.println("  SDA → A4");
    Serial.println("  SCL → A5");
    Serial.println("  VCC → 5V");
    Serial.println("  GND → GND");
    while (1); // Halt
  }

  Serial.println("[OK] OLED initialized successfully");
  
  // Display startup message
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
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);

  // Title
  display.setCursor(25, 0);
  display.println("EMOTION BOT");

  // Draw emotion face
  drawEmotionFace(currentEmotion);

  // Emotion label
  display.setCursor(0, 42);
  display.print("Mood: ");
  display.println(currentEmotion);

  // Scrolling response text at bottom
  drawScrollingText();

  display.display();
}

void drawEmotionFace(String emotion) {
  int centerX = 70;
  int centerY = 22;
  int faceRadius = 15;

  // Draw face circle
  display.drawCircle(centerX, centerY, faceRadius, SSD1306_WHITE);

  // Draw eyes
  int eyeY = centerY - 5;
  int leftEyeX = centerX - 6;
  int rightEyeX = centerX + 6;
  
  display.fillCircle(leftEyeX, eyeY, 2, SSD1306_WHITE);
  display.fillCircle(rightEyeX, eyeY, 2, SSD1306_WHITE);

  // Draw mouth based on emotion
  int mouthY = centerY + 6;

  if (emotion == "Happy") {
    // Smile
    display.drawLine(centerX - 6, mouthY, centerX - 3, mouthY + 3, SSD1306_WHITE);
    display.drawLine(centerX - 3, mouthY + 3, centerX + 3, mouthY + 3, SSD1306_WHITE);
    display.drawLine(centerX + 3, mouthY + 3, centerX + 6, mouthY, SSD1306_WHITE);
  } 
  else if (emotion == "Sad") {
    // Frown
    display.drawLine(centerX - 6, mouthY - 2, centerX - 3, mouthY + 1, SSD1306_WHITE);
    display.drawLine(centerX - 3, mouthY + 1, centerX + 3, mouthY + 1, SSD1306_WHITE);
    display.drawLine(centerX + 3, mouthY + 1, centerX + 6, mouthY - 2, SSD1306_WHITE);
  } 
  else if (emotion == "Angry") {
    // Angry expression
    display.drawLine(centerX - 8, eyeY - 2, centerX - 5, eyeY - 4, SSD1306_WHITE);
    display.drawLine(centerX + 8, eyeY - 2, centerX + 5, eyeY - 4, SSD1306_WHITE);
    display.drawLine(centerX - 6, mouthY, centerX + 6, mouthY, SSD1306_WHITE);
  }
  else if (emotion == "Surprise") {
    // Open mouth
    display.drawCircle(centerX, mouthY, 3, SSD1306_WHITE);
  }
  else if (emotion == "Fear") {
    // Wide open mouth
    display.drawCircle(centerX, mouthY, 4, SSD1306_WHITE);
  }
  else if (emotion == "Disgust") {
    // Disgusted look
    display.drawLine(leftEyeX - 2, eyeY, leftEyeX + 2, eyeY, SSD1306_WHITE);
    display.drawLine(rightEyeX - 2, eyeY, rightEyeX + 2, eyeY, SSD1306_WHITE);
    display.drawLine(centerX - 6, mouthY - 2, centerX + 6, mouthY + 2, SSD1306_WHITE);
  }
  else {
    // Neutral
    display.drawLine(centerX - 6, mouthY, centerX + 6, mouthY, SSD1306_WHITE);
  }
}

void drawScrollingText() {
  unsigned long currentTime = millis();
  
  // Update scroll position
  if (currentTime - lastScrollTime >= scrollSpeed) {
    scrollX--;
    lastScrollTime = currentTime;
    
    // Reset when text goes off screen
    if (scrollX < -80) {
      scrollX = SCREEN_WIDTH;
    }
  }

  // Draw scrolling text
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(scrollX, 54);
  display.println(currentResponse);
}

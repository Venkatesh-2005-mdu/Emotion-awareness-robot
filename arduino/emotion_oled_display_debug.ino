/*
  Emotion Awareness Robot - OLED Display with Serial Debugging
  
  Receives emotion label and AI response text via serial
  Displays emotion face with smooth scrolling response text
  
  Hardware:
  - Arduino Uno
  - SSD1306 128x64 I2C OLED display
  - USB serial connection to Flask server
  
  Wiring (OLED to Arduino):
  - SDA (Data) → A4
  - SCL (Clock) → A5
  - VCC → 5V
  - GND → GND
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

// Serial
String inputBuffer = "";
const int MAX_MESSAGE_LENGTH = 200;

// Emotion + Response storage
String currentEmotion = "Waiting";
String currentResponse = "Starting up...";

// Scrolling variables
int scrollX = SCREEN_WIDTH;
unsigned long lastScrollTime = 0;
const int scrollSpeed = 25; // lower = faster (milliseconds)

// Debug mode - set to true to see serial debug messages
const bool DEBUG = true;

void setup() {
  Serial.begin(9600);
  delay(500);
  
  if (DEBUG) {
    Serial.println("\n\n===== EMOTION BOT OLED STARTING =====");
  }

  if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    if (DEBUG) Serial.println("ERROR: SSD1306 allocation failed");
    while (1);
  }

  if (DEBUG) Serial.println("[OK] OLED initialized");

  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(15, 28);
  display.println("Emotion Bot");
  display.setCursor(10, 40);
  display.println("Initializing...");
  display.display();
  
  if (DEBUG) Serial.println("[OK] Display ready - waiting for emotion data");
  
  delay(1000);
}

void loop() {
  // Read Serial Data
  if (Serial.available() > 0) {
    char inChar = Serial.read();

    if (DEBUG) {
      Serial.print("Serial char: ");
      Serial.print((int)inChar);
      Serial.print(" = '");
      Serial.print(inChar);
      Serial.println("'");
    }

    if (inChar == '\n') {
      if (DEBUG) {
        Serial.print("Full message received: ");
        Serial.println(inputBuffer);
      }
      
      processEmotion(inputBuffer);
      inputBuffer = "";
    } 
    else if (inChar != '\r') {
      if (inputBuffer.length() < MAX_MESSAGE_LENGTH) {
        inputBuffer += inChar;
      }
    }
  }

  // Update scrolling text
  updateDisplay();
}

void processEmotion(String message) {
  if (DEBUG) Serial.println("--- Processing emotion message ---");

  // Extract emotion
  int emotionStart = message.indexOf("EMOTION:") + 8;
  int emotionEnd = message.indexOf("|", emotionStart);
  
  if (emotionStart == 7) { // Not found
    if (DEBUG) Serial.println("ERROR: No EMOTION: prefix found");
    return;
  }
  
  if (emotionEnd == -1) emotionEnd = message.length();
  currentEmotion = message.substring(emotionStart, emotionEnd);
  currentEmotion.trim();

  // Extract response
  int responseStart = message.indexOf("RESPONSE:") + 9;
  if (responseStart == 8) { // Not found
    if (DEBUG) Serial.println("ERROR: No RESPONSE: prefix found");
    return;
  }
  
  currentResponse = message.substring(responseStart);
  currentResponse.trim();

  scrollX = SCREEN_WIDTH; // reset scroll

  if (DEBUG) {
    Serial.print("[OK] Emotion: ");
    Serial.println(currentEmotion);
    Serial.print("[OK] Response: ");
    Serial.println(currentResponse);
  }
}

void updateDisplay() {
  display.clearDisplay();

  // Title
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(28, 0);
  display.println("EMOTION BOT");

  // Draw face
  drawFace(currentEmotion);

  // Emotion label
  display.setCursor(0, 42);
  display.setTextSize(1);
  display.print("Mood: ");
  display.println(currentEmotion);

  // Scrolling text at bottom
  scrollText();

  display.display();
}

void drawFace(String emotion) {
  int centerX = 64;
  int centerY = 22;
  int faceRadius = 18;

  // Draw face circle
  display.drawCircle(centerX, centerY, faceRadius, SSD1306_WHITE);

  int eyeOffsetX = 7;
  int eyeY = centerY - 5;

  int leftEyeX = centerX - eyeOffsetX;
  int rightEyeX = centerX + eyeOffsetX;

  // Default eyes (filled circles)
  display.fillCircle(leftEyeX, eyeY, 2, SSD1306_WHITE);
  display.fillCircle(rightEyeX, eyeY, 2, SSD1306_WHITE);

  int mouthY = centerY + 7;

  if (emotion == "Happy") {
    // Happy: smile
    display.drawLine(centerX - 8, mouthY, centerX - 4, mouthY + 3, SSD1306_WHITE);
    display.drawLine(centerX - 4, mouthY + 3, centerX + 4, mouthY + 3, SSD1306_WHITE);
    display.drawLine(centerX + 4, mouthY + 3, centerX + 8, mouthY, SSD1306_WHITE);

  } else if (emotion == "Sad") {
    // Sad: frown
    display.drawLine(centerX - 8, mouthY + 3, centerX - 4, mouthY, SSD1306_WHITE);
    display.drawLine(centerX - 4, mouthY, centerX + 4, mouthY, SSD1306_WHITE);
    display.drawLine(centerX + 4, mouthY, centerX + 8, mouthY + 3, SSD1306_WHITE);

  } else if (emotion == "Angry") {
    // Angry: straight line mouth with angled eyebrows
    display.drawLine(centerX - 6, eyeY - 2, centerX - 4, eyeY - 4, SSD1306_WHITE); // left brow
    display.drawLine(centerX + 6, eyeY - 2, centerX + 4, eyeY - 4, SSD1306_WHITE); // right brow
    display.drawLine(centerX - 8, mouthY, centerX + 8, mouthY, SSD1306_WHITE); // straight mouth

  } else if (emotion == "Surprise") {
    // Surprise: O-shaped mouth
    display.drawCircle(centerX, mouthY, 4, SSD1306_WHITE);

  } else if (emotion == "Fear") {
    // Fear: wide O-shaped mouth
    display.drawCircle(centerX, mouthY + 2, 5, SSD1306_WHITE);

  } else if (emotion == "Disgust") {
    // Disgust: closed eyes with twisted mouth
    display.drawLine(leftEyeX - 2, eyeY, leftEyeX + 2, eyeY, SSD1306_WHITE);
    display.drawLine(rightEyeX - 2, eyeY, rightEyeX + 2, eyeY, SSD1306_WHITE);
    display.drawLine(centerX - 6, mouthY - 2, centerX + 6, mouthY + 2, SSD1306_WHITE);

  } else {
    // Neutral: straight line mouth
    display.drawLine(centerX - 6, mouthY, centerX + 6, mouthY, SSD1306_WHITE);
  }
}

void scrollText() {
  unsigned long currentTime = millis();
  
  // Check if it's time to scroll
  if (currentTime - lastScrollTime >= scrollSpeed) {
    scrollX--;
    lastScrollTime = currentTime;
    
    // Reset scroll position when text goes off screen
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

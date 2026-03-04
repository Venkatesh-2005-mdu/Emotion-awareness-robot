/*
  Emotion Awareness Robot - OLED with Smooth Scrolling Text
  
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
String currentEmotion = "Neutral";
String currentResponse = "Waiting for message...";

// Scrolling variables
int scrollX = SCREEN_WIDTH;
unsigned long lastScrollTime = 0;
const int scrollSpeed = 25; // lower = faster (milliseconds)

void setup() {

  Serial.begin(9600);

  if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    while (1);
  }

  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(20, 30);
  display.println("Emotion Bot Ready");
  display.display();
  
  delay(2000);
  display.clearDisplay();
  display.display();
}

void loop() {

  // Read Serial Data
  if (Serial.available() > 0) {
    char inChar = Serial.read();

    if (inChar == '\n') {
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

  int emotionStart = message.indexOf("EMOTION:") + 8;
  int emotionEnd = message.indexOf("|", emotionStart);
  if (emotionEnd == -1) emotionEnd = message.length();
  currentEmotion = message.substring(emotionStart, emotionEnd);

  int responseStart = message.indexOf("RESPONSE:") + 9;
  currentResponse = message.substring(responseStart);

  scrollX = SCREEN_WIDTH; // reset scroll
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
    // Angry: eyebrows and straight mouth
    display.drawLine(leftEyeX - 3, eyeY - 5, leftEyeX + 3, eyeY - 2, SSD1306_WHITE);  // left brow
    display.drawLine(rightEyeX - 3, eyeY - 2, rightEyeX + 3, eyeY - 5, SSD1306_WHITE); // right brow
    display.drawLine(centerX - 8, mouthY, centerX + 8, mouthY, SSD1306_WHITE);        // angry mouth

  } else if (emotion == "Surprise") {
    // Surprise: O mouth
    display.drawCircle(centerX, mouthY, 3, SSD1306_WHITE);

  } else if (emotion == "Fear") {
    // Fear: wide eyes and O mouth
    display.fillCircle(leftEyeX, eyeY, 3, SSD1306_WHITE);
    display.fillCircle(rightEyeX, eyeY, 3, SSD1306_WHITE);
    display.drawCircle(centerX, mouthY, 3, SSD1306_WHITE);

  } else if (emotion == "Disgust") {
    // Disgust: closed eyes and twisted mouth
    display.drawLine(leftEyeX - 3, eyeY, leftEyeX + 3, eyeY, SSD1306_WHITE);      // left closed eye
    display.drawLine(rightEyeX - 3, eyeY, rightEyeX + 3, eyeY, SSD1306_WHITE);    // right closed eye
    display.drawLine(centerX - 6, mouthY, centerX + 6, mouthY + 3, SSD1306_WHITE); // twisted mouth

  } else {
    // Neutral: straight mouth
    display.drawLine(centerX - 8, mouthY, centerX + 8, mouthY, SSD1306_WHITE);
  }
}

void scrollText() {

  unsigned long currentTime = millis();

  if (currentTime - lastScrollTime > scrollSpeed) {

    display.setTextSize(1);
    display.setTextColor(SSD1306_WHITE);
    display.setCursor(scrollX, 54);
    display.print(currentResponse);

    scrollX--;

    int textWidth = currentResponse.length() * 6;

    if (scrollX < -textWidth) {
      scrollX = SCREEN_WIDTH;
    }

    lastScrollTime = currentTime;
  }
}

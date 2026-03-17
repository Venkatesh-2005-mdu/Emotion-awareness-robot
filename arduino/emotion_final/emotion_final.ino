/*
  Emotion Awareness Robot - OLED with Smooth Scrolling Text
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
const int scrollSpeed = 25; // lower = faster

void setup() {

  Serial.begin(9600);
  pinMode(LED_BUILTIN, OUTPUT); // Debug LED
  digitalWrite(LED_BUILTIN, LOW);
  if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    while (1);
  }
  display.clearDisplay();
  display.display();
}

void loop() {

  // Robust serial read with buffer overflow protection
  while (Serial.available() > 0) {
    char c = Serial.read();
    if (c == '\n') {
      if (inputBuffer.length() > 0) {
        // Blink LED to show message received
        digitalWrite(LED_BUILTIN, HIGH);
        delay(80);
        digitalWrite(LED_BUILTIN, LOW);
        processEmotion(inputBuffer);
        inputBuffer = "";
      }
    } else if (c != '\r') {
      if (inputBuffer.length() < MAX_MESSAGE_LENGTH) {
        inputBuffer += c;
      } else {
        // Buffer overflow protection: clear buffer
        inputBuffer = "";
      }
    }
  }
  updateDisplay();
}

void processEmotion(String message) {
  int emotionStart = message.indexOf("EMOTION:");
  if (emotionStart == -1) return;
  emotionStart += 8;
  int emotionEnd = message.indexOf("|", emotionStart);
  if (emotionEnd == -1) emotionEnd = message.length();
  currentEmotion = message.substring(emotionStart, emotionEnd);
  currentEmotion.trim();

  int responseStart = message.indexOf("RESPONSE:");
  if (responseStart == -1) return;
  responseStart += 9;
  currentResponse = message.substring(responseStart);
  currentResponse.trim();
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
  display.print("Emotion: ");
  display.println(currentEmotion);

  // Scrolling text at bottom
  scrollText();

  display.display();
}

void drawFace(String emotion) {

  int centerX = 64;
  int centerY = 22;
  int faceRadius = 18;

  display.drawCircle(centerX, centerY, faceRadius, SSD1306_WHITE);

  int eyeOffsetX = 7;
  int eyeY = centerY - 5;

  int leftEyeX = centerX - eyeOffsetX;
  int rightEyeX = centerX + eyeOffsetX;

  display.fillCircle(leftEyeX, eyeY, 2, SSD1306_WHITE);
  display.fillCircle(rightEyeX, eyeY, 2, SSD1306_WHITE);

  int mouthY = centerY + 7;

  if (emotion == "Happy") {
    display.drawLine(centerX - 8, mouthY, centerX - 4, mouthY + 3, SSD1306_WHITE);
    display.drawLine(centerX - 4, mouthY + 3, centerX + 4, mouthY + 3, SSD1306_WHITE);
    display.drawLine(centerX + 4, mouthY + 3, centerX + 8, mouthY, SSD1306_WHITE);

  } else if (emotion == "Sad") {
    display.drawLine(centerX - 8, mouthY + 3, centerX - 4, mouthY, SSD1306_WHITE);
    display.drawLine(centerX - 4, mouthY, centerX + 4, mouthY, SSD1306_WHITE);
    display.drawLine(centerX + 4, mouthY, centerX + 8, mouthY + 3, SSD1306_WHITE);

  } else if (emotion == "Angry") {
    display.drawLine(leftEyeX - 3, eyeY - 5, leftEyeX + 3, eyeY - 2, SSD1306_WHITE);
    display.drawLine(rightEyeX - 3, eyeY - 2, rightEyeX + 3, eyeY - 5, SSD1306_WHITE);
    display.drawLine(centerX - 8, mouthY, centerX + 8, mouthY, SSD1306_WHITE);

  } else if (emotion == "Surprise") {
    display.drawCircle(centerX, mouthY, 3, SSD1306_WHITE);

  } else if (emotion == "Fear") {
    display.fillCircle(leftEyeX, eyeY, 3, SSD1306_WHITE);
    display.fillCircle(rightEyeX, eyeY, 3, SSD1306_WHITE);
    display.drawCircle(centerX, mouthY, 3, SSD1306_WHITE);

  } else if (emotion == "Disgust") {
    display.drawLine(leftEyeX - 3, eyeY, leftEyeX + 3, eyeY, SSD1306_WHITE);
    display.drawLine(rightEyeX - 3, eyeY, rightEyeX + 3, eyeY, SSD1306_WHITE);
    display.drawLine(centerX - 6, mouthY, centerX + 6, mouthY + 3, SSD1306_WHITE);

  } else {
    display.drawLine(centerX - 8, mouthY, centerX + 8, mouthY, SSD1306_WHITE);
  }
}

void scrollText() {

  unsigned long currentTime = millis();

  if (currentTime - lastScrollTime > scrollSpeed) {

    display.setTextSize(1);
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
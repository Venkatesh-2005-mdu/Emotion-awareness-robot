/*
  Emotion Awareness Robot - Arduino OLED Display
  
  Receives emotion label and AI response text via serial
  Displays emotion emoji/face + response on 128x64 I2C OLED display
  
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

// OLED display setup
#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

// Serial buffer
String inputBuffer = "";
const int MAX_MESSAGE_LENGTH = 200;

void setup() {
  // Initialize serial communication
  Serial.begin(9600);
  
  // Initialize OLED display
  if (!display.begin(SSD1306_I2C_ADDRESS, OLED_RESET)) {
    while (1); // Halt if display fails
  }
  
  // Display initialization message
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(0, 0);
  display.println("Emotion Bot");
  display.println("Initializing...");
  display.display();
  
  delay(2000);
  display.clearDisplay();
  display.setCursor(0, 0);
  display.println("Waiting for emotion...");
  display.display();
}

void loop() {
  // Read incoming serial data
  if (Serial.available() > 0) {
    char inChar = Serial.read();
    
    if (inChar == '\n') {
      // End of message - process it
      processEmotion(inputBuffer);
      inputBuffer = "";
    } else if (inChar != '\r') {
      // Add character to buffer
      if (inputBuffer.length() < MAX_MESSAGE_LENGTH) {
        inputBuffer += inChar;
      }
    }
  }
}

void processEmotion(String message) {
  // Parse message format: "EMOTION:Happy|RESPONSE:This is the AI response text"
  
  String emotion = "";
  String response = "";
  
  // Extract emotion
  int emotionStart = message.indexOf("EMOTION:") + 8;
  int emotionEnd = message.indexOf("|", emotionStart);
  if (emotionEnd == -1) emotionEnd = message.length();
  emotion = message.substring(emotionStart, emotionEnd);
  
  // Extract response
  int responseStart = message.indexOf("RESPONSE:") + 9;
  response = message.substring(responseStart);
  
  // Display on OLED
  displayEmotion(emotion, response);
}

void displayEmotion(String emotion, String response) {
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  
  // Display emotion emoji/face
  displayEmotionFace(emotion);
  
  // Display emotion label
  display.setTextSize(2);
  display.setCursor(50, 0);
  display.println(emotion);
  
  // Display AI response (wrapped)
  display.setTextSize(1);
  display.setCursor(0, 30);
  wrapText(response, 20); // 20 chars per line for 128px width
  
  display.display();
}

void displayEmotionFace(String emotion) {
  // Draw ASCII emotion faces in top-left
  display.setTextSize(2);
  display.setCursor(0, 0);
  
  if (emotion == "Happy") {
    display.println(":-)");;
  } else if (emotion == "Sad") {
    display.println(":-(");
  } else if (emotion == "Angry") {
    display.println(">:-(");
  } else if (emotion == "Neutral") {
    display.println(":-|");
  } else if (emotion == "Fear") {
    display.println(":O");
  } else if (emotion == "Surprise") {
    display.println(":O");
  } else if (emotion == "Disgust") {
    display.println(":-P");
  } else {
    display.println(":)");
  }
}

void wrapText(String text, int charsPerLine) {
  // Wrap text to fit on display
  int cursorY = 30;
  String currentLine = "";
  
  for (int i = 0; i < text.length(); i++) {
    currentLine += text[i];
    
    if (currentLine.length() >= charsPerLine || text[i] == ' ') {
      // If we hit space or line limit, try to wrap at space
      if (text[i] == ' ' || currentLine.length() >= charsPerLine) {
        display.setCursor(0, cursorY);
        display.println(currentLine);
        currentLine = "";
        cursorY += 10;
        
        if (cursorY > SCREEN_HEIGHT - 10) {
          break; // Stop if we run out of space
        }
      }
    }
  }
  
  // Print remaining text
  if (currentLine.length() > 0) {
    display.setCursor(0, cursorY);
    display.println(currentLine);
  }
}

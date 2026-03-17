/*
  Emotion Awareness Robot - OLED Display with Serial Input
  
  BASED ON PROVEN WORKING SIMPLE TEST
  Displays emotion face + scrolling response text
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

void setup() {
  Serial.begin(9600);
  delay(1000);
  
  Serial.println("\n===== EMOTION BOT OLED =====");
  
  // Initialize exactly like the working simple test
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
    Serial.println("Format: EMOTION:Happy|RESPONSE:Your message\n");
  } 
  else {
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
        
        // Parse EMOTION:XXX|RESPONSE:YYY
        int pipeIdx = inputBuffer.indexOf("|");
        if (pipeIdx > 0) {
          currentEmotion = inputBuffer.substring(8, pipeIdx);
          currentEmotion.trim();
          Serial.print("[EMOTION] ");
          Serial.println(currentEmotion);
          
          int respIdx = inputBuffer.indexOf("RESPONSE:");
          if (respIdx > 0) {
            currentResponse = inputBuffer.substring(respIdx + 9);
            currentResponse.trim();
            Serial.print("[RESPONSE] ");
            Serial.println(currentResponse);
          }
        }
        
        scrollX = SCREEN_WIDTH;
        inputBuffer = "";
      }
    } 
    else if (c != '\r') {
      inputBuffer += c;
    }
  }
  
  // Update display
  updateDisplay();
}

void updateDisplay() {
  unsigned long now = millis();
  if (now - lastScrollTime < 50) {
    return;
  }
  lastScrollTime = now;
  
  display.clearDisplay();
  
  // Left: Emotion faces (simple ASCII-style)
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(5, 5);
  display.println("Emotion:");
  display.setCursor(8, 15);
  display.println(currentEmotion);
  
  // Draw simple face
  if (currentEmotion == "Happy") {
    display.println("   :-)");
  }
  else if (currentEmotion == "Sad") {
    display.println("   :-(");
  }
  else if (currentEmotion == "Angry") {
    display.println("   >:(");
  }
  else if (currentEmotion == "Fear") {
    display.println("   :-O");
  }
  else if (currentEmotion == "Surprise") {
    display.println("   :-O");
  }
  else if (currentEmotion == "Disgust") {
    display.println("   :-P");
  }
  else {
    display.println("   :-|");
  }
  
  // Bottom: Scrolling response text
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(scrollX, 50);
  display.println(currentResponse);
  
  scrollX--;
  if (scrollX < -(currentResponse.length() * 6)) {
    scrollX = SCREEN_WIDTH;
  }
  
  display.display();
}

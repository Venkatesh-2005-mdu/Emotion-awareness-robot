/*
  MINIMAL TEST - Exact working code + emotion label
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

String inputBuffer = "";
String lastMessage = "Ready!";
String lastEmotion = "Neutral";

void setup() {
  Serial.begin(9600);
  delay(1000);
  
  Serial.println("\n===== EMOTION BOT =====\n");
  
  if (display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    Serial.println("[OK] OLED initialized!");
    
    display.clearDisplay();
    display.setTextSize(1);
    display.setTextColor(SSD1306_WHITE);
    display.setCursor(10, 20);
    display.println("Emotion Bot");
    display.setCursor(15, 35);
    display.println("Ready!");
    display.display();
    
    Serial.println("[OK] Display shows ready\n");
  } else {
    Serial.println("[ERROR] OLED init failed!");
  }
}

void loop() {
  if (Serial.available() > 0) {
    char c = Serial.read();
    
    if (c == '\n') {
      if (inputBuffer.length() > 0) {
        Serial.print("Received: ");
        Serial.println(inputBuffer);
        
        // Extract emotion
        int emotionIdx = inputBuffer.indexOf("EMOTION:");
        int responseIdx = inputBuffer.indexOf("RESPONSE:");
        int pipeIdx = inputBuffer.indexOf("|");
        
        if (emotionIdx >= 0 && pipeIdx > emotionIdx) {
          lastEmotion = inputBuffer.substring(emotionIdx + 8, pipeIdx);
          lastEmotion.trim();
        }
        
        if (responseIdx >= 0) {
          lastMessage = inputBuffer.substring(responseIdx + 9);
          lastMessage.trim();
        }
        
        Serial.print("Emotion: ");
        Serial.println(lastEmotion);
        Serial.print("Message: ");
        Serial.println(lastMessage);
        
        inputBuffer = "";
      }
    } 
    else if (c != '\r') {
      inputBuffer += c;
    }
  }
  
  // Update display
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(0, 0);
  display.println("Emotion:");
  display.setCursor(0, 10);
  display.println(lastEmotion);
  display.setCursor(0, 25);
  display.println("Message:");
  display.setCursor(0, 35);
  display.println(lastMessage.substring(0, 20));
  display.display();
  
  delay(100);
}

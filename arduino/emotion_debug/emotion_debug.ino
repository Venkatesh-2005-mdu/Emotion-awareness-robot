/*
  EMOTION BOT OLED - DEBUG VERSION
  Tests serial message parsing and display update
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
unsigned long lastDisplayUpdate = 0;
int updateCount = 0;

void setup() {
  Serial.begin(9600);
  delay(1000);
  
  Serial.println("\n===== EMOTION BOT DEBUG =====\n");
  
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
    
    Serial.println("[OK] Display ready\n");
  } else {
    Serial.println("[ERROR] OLED init failed!");
  }
  
  Serial.println("Waiting for Flask messages...\n");
}

void loop() {
  // Read serial data
  if (Serial.available() > 0) {
    char c = Serial.read();
    
    // Echo received character
    Serial.print(c);
    
    if (c == '\n') {
      Serial.println();  // New line after received message
      
      if (inputBuffer.length() > 0) {
        Serial.print("[BUFFER] Received ");
        Serial.print(inputBuffer.length());
        Serial.println(" chars");
        
        // Find key parts
        int emotionIdx = inputBuffer.indexOf("EMOTION:");
        int responseIdx = inputBuffer.indexOf("RESPONSE:");
        int pipeIdx = inputBuffer.indexOf("|");
        
        Serial.print("[PARSE] EMOTION at: ");
        Serial.println(emotionIdx);
        Serial.print("[PARSE] RESPONSE at: ");
        Serial.println(responseIdx);
        Serial.print("[PARSE] PIPE at: ");
        Serial.println(pipeIdx);
        
        // Extract emotion
        if (emotionIdx >= 0 && pipeIdx > emotionIdx) {
          lastEmotion = inputBuffer.substring(emotionIdx + 8, pipeIdx);
          lastEmotion.trim();
          Serial.print("[EMOTION] '");
          Serial.print(lastEmotion);
          Serial.println("'");
        }
        
        // Extract response
        if (responseIdx >= 0) {
          lastMessage = inputBuffer.substring(responseIdx + 9);
          lastMessage.trim();
          Serial.print("[MESSAGE] '");
          Serial.print(lastMessage.substring(0, 30));
          Serial.println("...'");
        }
        
        inputBuffer = "";
        lastDisplayUpdate = 0;  // Force immediate display update
      }
    }
    else if (c != '\r') {
      inputBuffer += c;
    }
  }
  
  // Update display every 100ms
  unsigned long now = millis();
  if (now - lastDisplayUpdate >= 100) {
    lastDisplayUpdate = now;
    updateCount++;
    
    display.clearDisplay();
    display.setTextSize(1);
    display.setTextColor(SSD1306_WHITE);
    
    // Row 1: Emotion label
    display.setCursor(0, 0);
    display.print("Emotion: ");
    display.println(lastEmotion);
    
    // Row 2: Simple face
    display.setCursor(0, 12);
    if (lastEmotion == "happy" || lastEmotion == "Happy") {
      display.println("  :-)");
    }
    else if (lastEmotion == "sad" || lastEmotion == "Sad") {
      display.println("  :-(");
    }
    else if (lastEmotion == "angry" || lastEmotion == "Angry") {
      display.println("  >:(");
    }
    else {
      display.println("  :-|");
    }
    
    // Row 3: Divider
    display.setCursor(0, 25);
    display.println("----------");
    
    // Row 4: Message (first 20 chars)
    display.setCursor(0, 35);
    display.println(lastMessage.substring(0, 20));
    
    // Row 5: Update counter
    display.setCursor(90, 55);
    display.setTextSize(0);
    display.print(updateCount);
    
    display.display();
  }
}

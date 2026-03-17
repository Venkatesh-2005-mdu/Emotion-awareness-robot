/*
  Simple OLED + Serial Test
  Based on the working find_oled_address.ino
  
  Can receive serial messages and display them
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

void setup() {
  Serial.begin(9600);
  delay(1000);
  
  Serial.println("\n===== EMOTION BOT - SIMPLE TEST =====\n");
  
  // Initialize using the EXACT same approach as find_oled_address.ino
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
    
    Serial.println("[OK] Display shows 'Emotion Bot Ready!'\n");
  } else {
    Serial.println("[ERROR] OLED init failed!");
  }
  
  Serial.println("Send messages in format:");
  Serial.println("EMOTION:Happy|RESPONSE:You are great!\n");
}

void loop() {
  // Read serial
  if (Serial.available() > 0) {
    char c = Serial.read();
    
    if (c == '\n') {
      if (inputBuffer.length() > 0) {
        Serial.print("Received: ");
        Serial.println(inputBuffer);
        
        lastMessage = inputBuffer;
        inputBuffer = "";
        
        // Update display
        display.clearDisplay();
        display.setTextSize(1);
        display.setTextColor(SSD1306_WHITE);
        display.setCursor(0, 0);
        display.println("Message:");
        display.setCursor(0, 15);
        display.println(lastMessage.substring(0, 20));
        display.display();
      }
    } 
    else if (c != '\r') {
      inputBuffer += c;
    }
  }
}

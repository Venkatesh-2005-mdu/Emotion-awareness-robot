/*
  Simple OLED Address Finder
  
  Tests common OLED addresses one by one
  Shows which address works
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1

void setup() {
  Serial.begin(9600);
  delay(1000);
  
  Serial.println("\n===== OLED ADDRESS TEST =====\n");
  
  // Common OLED addresses to try
  byte addresses[] = {0x3C, 0x3D, 0x78, 0x27, 0x38, 0x76};
  
  for (int i = 0; i < 6; i++) {
    byte addr = addresses[i];
    
    Serial.print("Testing address 0x");
    if (addr < 16) Serial.print("0");
    Serial.print(addr, HEX);
    Serial.print("... ");
    delay(100);
    
    Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);
    
    if (display.begin(SSD1306_SWITCHCAPVCC, addr)) {
      Serial.println("FOUND!");
      
      // Display test
      display.clearDisplay();
      display.setTextSize(2);
      display.setTextColor(SSD1306_WHITE);
      display.setCursor(20, 20);
      display.println("FOUND!");
      display.setCursor(10, 45);
      display.print("Addr: 0x");
      if (addr < 16) display.print("0");
      display.println(addr, HEX);
      display.display();
      
      Serial.println("OLED is displaying on screen now!");
      Serial.print("USE THIS ADDRESS: 0x");
      if (addr < 16) Serial.print("0");
      Serial.println(addr, HEX);
      
      while(1); // Stop here
    } else {
      Serial.println("No");
      delay(100);
    }
  }
  
  Serial.println("\nNo addresses worked!");
  Serial.println("Your OLED might be at a different address.");
}

void loop() {
}

/*
  RAW DATA RECEIVER TEST
  Shows any data received on OLED (debugging serial communication)
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

String inputBuffer = "";
int bytesReceived = 0;
int messagesReceived = 0;
unsigned long lastDataTime = 0;

void setup() {
  Serial.begin(9600);
  delay(500);
  
  if (display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    display.clearDisplay();
    display.setTextSize(1);
    display.setTextColor(SSD1306_WHITE);
    display.setCursor(5, 5);
    display.println("RAW RX TEST");
    display.setCursor(5, 20);
    display.println("Waiting for data...");
    display.display();
  }
}

void loop() {
  // Read any incoming data
  if (Serial.available() > 0) {
    char c = Serial.read();
    bytesReceived++;
    lastDataTime = millis();
    
    if (c == '\n') {
      messagesReceived++;
      inputBuffer = "";  // Clear after newline
    } else if (c != '\r') {
      if (inputBuffer.length() < 50) {
        inputBuffer += c;
      }
    }
  }
  
  // Update display every 100ms
  static unsigned long lastUpdate = 0;
  if (millis() - lastUpdate > 100) {
    lastUpdate = millis();
    
    display.clearDisplay();
    display.setTextSize(1);
    display.setTextColor(SSD1306_WHITE);
    
    // Status
    display.setCursor(0, 0);
    display.println("RAW RX TEST");
    
    // Bytes received
    display.setCursor(0, 12);
    display.print("Bytes: ");
    display.println(bytesReceived);
    
    // Messages received
    display.setCursor(0, 22);
    display.print("Msgs: ");
    display.println(messagesReceived);
    
    // Last data received
    unsigned long timeSinceData = millis() - lastDataTime;
    display.setCursor(0, 32);
    display.print("Last: ");
    if (timeSinceData < 1000) {
      display.print("NOW");
    } else if (timeSinceData < 5000) {
      display.print(timeSinceData / 1000);
      display.println("s ago");
    } else {
      display.println("waiting...");
    }
    
    // Current buffer
    display.setCursor(0, 45);
    display.print("Buffer: ");
    if (inputBuffer.length() > 0) {
      display.println(inputBuffer.substring(0, 12));
    } else {
      display.println("(empty)");
    }
    
    display.display();
  }
}

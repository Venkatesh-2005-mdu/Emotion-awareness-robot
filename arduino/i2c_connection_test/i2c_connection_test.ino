/*
  I2C Connection Tester
  
  Tests if OLED is properly connected to Arduino I2C bus
*/

#include <Wire.h>

void setup() {
  Serial.begin(9600);
  delay(1000);
  
  Serial.println("\n===== I2C CONNECTION TEST =====\n");
  
  // Initialize I2C bus
  Wire.begin();
  delay(500);
  
  Serial.println("Testing I2C connection to address 0x3C...\n");
  
  // Test 1: Basic I2C communication
  Wire.beginTransmission(0x3C);
  byte error = Wire.endTransmission();
  
  Serial.print("I2C Response: ");
  if (error == 0) {
    Serial.println("SUCCESS - Device responds at 0x3C");
  } else {
    Serial.print("ERROR code ");
    Serial.println(error);
    Serial.println("Possible causes:");
    Serial.println("  0 = Success");
    Serial.println("  1 = Data too long");
    Serial.println("  2 = NACK on address");
    Serial.println("  3 = NACK on data");
    Serial.println("  4 = Other error");
  }
  
  // Test 2: Check wiring
  Serial.println("\nWiring checklist:");
  Serial.println("[CHECK] OLED SDA → Arduino A4");
  Serial.println("[CHECK] OLED SCL → Arduino A5");
  Serial.println("[CHECK] OLED VCC → Arduino 5V");
  Serial.println("[CHECK] OLED GND → Arduino GND");
  Serial.println("[CHECK] USB cable connected");
  
  Serial.println("\nIf I2C shows ERROR:");
  Serial.println("1. Disconnect USB cable");
  Serial.println("2. Check each wire connection");
  Serial.println("3. Reconnect USB");
  Serial.println("4. Run this test again");
}

void loop() {
  delay(1000);
}

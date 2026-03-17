/*
  I2C Address Scanner
  
  This sketch scans all I2C addresses and reports what devices it finds.
  Helps identify the correct address of your OLED display.
*/

#include <Wire.h>

void setup() {
  Serial.begin(9600);
  delay(1000);
  
  Serial.println("\n\n===== I2C ADDRESS SCANNER =====");
  Serial.println("Scanning I2C addresses 0x00 to 0x7F...\n");
}

void loop() {
  Serial.println("Scanning...");
  
  int nDevices = 0;
  
  for(byte address = 1; address < 127; address++) {
    Wire.beginTransmission(address);
    byte error = Wire.endTransmission();
    
    if (error == 0) {
      Serial.print("Found I2C device at address: 0x");
      if (address < 16) {
        Serial.print("0");
      }
      Serial.print(address, HEX);
      Serial.println(" !");
      
      // Try to identify the device
      if (address == 0x3C || address == 0x3D) {
        Serial.println("  → Likely OLED display (standard address)");
      } else if (address == 0x50 || address == 0x51) {
        Serial.println("  → EEPROM");
      }
      
      nDevices++;
    }
  }
  
  if (nDevices == 0) {
    Serial.println("No I2C devices found!");
    Serial.println("Check wiring: SDA→A4, SCL→A5, VCC→5V, GND→GND\n");
  } else {
    Serial.print("\nTotal devices found: ");
    Serial.println(nDevices);
    Serial.println();
  }
  
  delay(5000); // Scan every 5 seconds
}

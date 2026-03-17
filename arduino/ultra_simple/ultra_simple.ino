/*
  ULTRA SIMPLE TEST - Just echo everything back
  No fancy stuff, just raw serial
*/

void setup() {
  Serial.begin(9600);
  delay(3000);  // Wait for serial port to be ready
  Serial.println("\n\nSerial Echo Test Started");
}

void loop() {
  // If there's any data, read and echo it back
  if (Serial.available() > 0) {
    byte incomingByte = Serial.read();
    
    // Echo it back
    Serial.write(incomingByte);
    
    // Also print what we got
    Serial.print("[got:");
    Serial.print(incomingByte);
    Serial.println("]");
  }
}

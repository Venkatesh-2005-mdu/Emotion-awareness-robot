/*
  SIMPLE DATA RX TEST - NO I2C NEEDED
  Just reads serial data and blinks LED
*/

const int LED_PIN = 13;  // Built-in LED
int bytesReceived = 0;
int messagesReceived = 0;
unsigned long lastDataTime = 0;

void setup() {
  Serial.begin(9600);
  delay(500);
  
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  
  Serial.println("\n===== SERIAL RX TEST =====");
  Serial.println("Waiting for data on COM11...\n");
}

void loop() {
  // Read any incoming data
  if (Serial.available() > 0) {
    char c = Serial.read();
    bytesReceived++;
    lastDataTime = millis();
    
    Serial.print(c);  // Echo received character
    
    if (c == '\n') {
      messagesReceived++;
      Serial.print("\n[MSG #");
      Serial.print(messagesReceived);
      Serial.println("]");
    }
  }
  
  // Blink LED if data recently received
  if (millis() - lastDataTime < 500) {
    digitalWrite(LED_PIN, HIGH);  // LED on while receiving
  } else {
    digitalWrite(LED_PIN, LOW);   // LED off while waiting
  }
  
  // Print stats every 5 seconds
  static unsigned long lastStats = 0;
  if (millis() - lastStats > 5000) {
    lastStats = millis();
    Serial.print("\n[STATS] Bytes: ");
    Serial.print(bytesReceived);
    Serial.print(" | Messages: ");
    Serial.println(messagesReceived);
  }
}

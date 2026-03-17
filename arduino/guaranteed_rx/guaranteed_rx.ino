/*
  GUARANTEED SERIAL READER
  Will definitely show data if it's arriving at RX pin
*/

const int LED_PIN = 13;
int bytesReceived = 0;
int messagesReceived = 0;
char lastChar = '?';
unsigned long lastByteTime = 0;

void setup() {
  // Initialize Serial FIRST, before anything else
  Serial.begin(9600);
  
  // Wait for serial to be ready
  delay(2000);
  
  // Now we're ready
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  
  // Send startup message
  Serial.println("\n\n");
  Serial.println("========== SERIAL RECEIVER ==========");
  Serial.println("Arduino ready at 9600 baud");
  Serial.println("Waiting for data on COM11...");
  Serial.println("====================================\n");
}

void loop() {
  // Check for incoming data - this is the core test
  while (Serial.available() > 0) {
    char c = Serial.read();
    
    bytesReceived++;
    lastByteTime = millis();
    lastChar = c;
    
    // Print the character (for debugging)
    Serial.print(c);
    
    // Count complete lines
    if (c == '\n') {
      messagesReceived++;
      Serial.print("[Message #");
      Serial.print(messagesReceived);
      Serial.println("]");
    }
    
    // Blink LED
    digitalWrite(LED_PIN, HIGH);
    delay(100);
    digitalWrite(LED_PIN, LOW);
  }
  
  // Print status every 3 seconds
  static unsigned long lastStatus = 0;
  if (millis() - lastStatus > 3000) {
    lastStatus = millis();
    
    Serial.print("\n[ALIVE] Bytes: ");
    Serial.print(bytesReceived);
    Serial.print(" | Msgs: ");
    Serial.print(messagesReceived);
    Serial.print(" | Last char: '");
    Serial.print(lastChar);
    Serial.println("'");
  }
  
  // Small delay to prevent loop from running too fast
  delay(10);
}

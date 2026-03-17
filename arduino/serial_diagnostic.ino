/*
  Arduino Serial Monitor Diagnostic Tool
  
  This sketch helps diagnose communication between Python and Arduino
  Upload this to test if data is arriving correctly
  
  Open Serial Monitor (Tools → Serial Monitor) at 9600 baud
*/

void setup() {
  Serial.begin(9600);
  Serial.println("\n\n===== ARDUINO SERIAL MONITOR TEST =====");
  Serial.println("Waiting for incoming data...");
  Serial.println("Format: EMOTION:Happy|RESPONSE:Hello\n");
}

void loop() {
  if (Serial.available() > 0) {
    String incoming = "";
    
    // Read until newline
    while (Serial.available() > 0) {
      char c = Serial.read();
      incoming += c;
      delay(5); // Small delay to allow next char to arrive
    }
    
    // Print what we received
    Serial.println("=== DATA RECEIVED ===");
    Serial.print("Length: ");
    Serial.println(incoming.length());
    Serial.print("Content: [");
    Serial.print(incoming);
    Serial.println("]");
    
    // Try to parse
    int emotionStart = incoming.indexOf("EMOTION:") + 8;
    int emotionEnd = incoming.indexOf("|", emotionStart);
    if (emotionEnd == -1) emotionEnd = incoming.length();
    
    String emotion = incoming.substring(emotionStart, emotionEnd);
    
    int responseStart = incoming.indexOf("RESPONSE:") + 9;
    String response = incoming.substring(responseStart);
    
    // Remove any trailing newline/carriage return
    response.trim();
    
    Serial.print("Emotion: [");
    Serial.print(emotion);
    Serial.println("]");
    Serial.print("Response: [");
    Serial.print(response);
    Serial.println("]");
    Serial.println("==================\n");
  }
  
  delay(100);
}

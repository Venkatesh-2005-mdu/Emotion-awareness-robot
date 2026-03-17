#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>

const char* ssid = "Unknown";
const char* password = "12345678";
const char* flask_server = "http://10.21.21.97:5000/emotion"; // Use your actual IP and port

void setup() {
  Serial.begin(115200);
  WiFi.begin(ssid, password);
  Serial.print("Connecting to WiFi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.print("\nConnected! IP: ");
  Serial.println(WiFi.localIP());
}

void loop() {
  if (WiFi.status() == WL_CONNECTED) {
    WiFiClient client;
    HTTPClient http;
    http.begin(client, flask_server);
    int httpCode = http.GET();
    if (httpCode == 200) {
      String payload = http.getString();
      Serial.println("Emotion from Flask: " + payload);
    } else {
      Serial.println("Error: " + String(httpCode));
    }
    http.end();
  } else {
    Serial.println("WiFi not connected!");
  }
  delay(2000); // Poll every 2 seconds
}
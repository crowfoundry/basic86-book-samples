// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
unsigned long ieprieksejais_ms = 0;
bool lampa_ieslegta = false;

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
  Serial.begin(115200);
}

void loop() {
  unsigned long tagad_ms = millis();
  if (tagad_ms - ieprieksejais_ms >= 500) {
    ieprieksejais_ms = tagad_ms;
    lampa_ieslegta = !lampa_ieslegta;
    digitalWrite(4, lampa_ieslegta);
  }
  if (digitalRead(5) == LOW) {
    Serial.println("Nospiests");
  }
}

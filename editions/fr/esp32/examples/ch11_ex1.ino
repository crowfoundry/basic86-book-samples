// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
unsigned long precedent_ms = 0;
bool lampe_allumee = false;

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  unsigned long maintenant_ms = millis();
  if (maintenant_ms - precedent_ms >= 500) {
    precedent_ms = maintenant_ms;
    lampe_allumee = !lampe_allumee;
    digitalWrite(4, lampe_allumee);
  }
  if (digitalRead(5) == LOW) {
    Serial.println("Appuyé");
  }
}

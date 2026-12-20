// B86-PARTS: lamp
// B86-CIRCUIT: basic
void pulso(int espera_ms) {
  digitalWrite(4, HIGH);
  delay(espera_ms);
  digitalWrite(4, LOW);
  delay(espera_ms);
}

void setup() {
  pinMode(4, OUTPUT);
  pulso(100);
  pulso(300);
}

void loop() {
}

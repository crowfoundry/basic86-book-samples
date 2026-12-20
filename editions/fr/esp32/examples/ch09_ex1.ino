// B86-PARTS: lamp
// B86-CIRCUIT: basic
void impulsion(int attente_ms) {
  digitalWrite(4, HIGH);
  delay(attente_ms);
  digitalWrite(4, LOW);
  delay(attente_ms);
}

void setup() {
  pinMode(4, OUTPUT);
  impulsion(100);
  impulsion(300);
}

void loop() {
}

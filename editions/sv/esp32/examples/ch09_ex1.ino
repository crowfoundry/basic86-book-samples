// B86-PARTS: lamp
// B86-CIRCUIT: basic
void puls(int vanta_ms) {
  digitalWrite(4, HIGH);
  delay(vanta_ms);
  digitalWrite(4, LOW);
  delay(vanta_ms);
}

void setup() {
  pinMode(4, OUTPUT);
  puls(100);
  puls(300);
}

void loop() {
}

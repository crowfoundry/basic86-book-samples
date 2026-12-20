// B86-PARTS: lamp
// B86-CIRCUIT: basic
void impulso(int attesa_ms) {
  digitalWrite(4, HIGH);
  delay(attesa_ms);
  digitalWrite(4, LOW);
  delay(attesa_ms);
}

void setup() {
  pinMode(4, OUTPUT);
  impulso(100);
  impulso(300);
}

void loop() {
}

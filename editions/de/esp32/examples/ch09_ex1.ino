// B86-PARTS: lamp
// B86-CIRCUIT: basic
void impuls(int warte_ms) {
  digitalWrite(4, HIGH);
  delay(warte_ms);
  digitalWrite(4, LOW);
  delay(warte_ms);
}

void setup() {
  pinMode(4, OUTPUT);
  impuls(100);
  impuls(300);
}

void loop() {
}

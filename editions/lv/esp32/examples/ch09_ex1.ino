// B86-PARTS: lamp
// B86-CIRCUIT: basic
void impulss(int gaidit_ms) {
  digitalWrite(4, HIGH);
  delay(gaidit_ms);
  digitalWrite(4, LOW);
  delay(gaidit_ms);
}

void setup() {
  pinMode(4, OUTPUT);
  impulss(100);
  impulss(300);
}

void loop() {
}

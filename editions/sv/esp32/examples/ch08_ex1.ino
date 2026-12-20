// B86-PARTS: lamp
// B86-CIRCUIT: basic
void setup() {
  pinMode(4, OUTPUT);
  for (int i = 0; i < 3; i = i + 1) {
    digitalWrite(4, HIGH);
    delay(100);
    digitalWrite(4, LOW);
    delay(100);
  }
}

void loop() {
}

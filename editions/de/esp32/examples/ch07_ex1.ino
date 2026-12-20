// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  bool gedrueckt = digitalRead(5) == LOW;
  if (gedrueckt) {
    digitalWrite(4, HIGH);
  } else {
    digitalWrite(4, LOW);
  }
}

// B86-PARTS: lamp,button
// TODO: Schalte die LED an GPIO4 ein, solange der Taster an GPIO5 gedrückt ist, und beim Loslassen aus. Gedrückt entspricht hier LOW.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

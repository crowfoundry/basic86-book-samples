// B86-PARTS: lamp,button
// TODO: Allume GPIO4 pendant l’appui sur GPIO5 et éteins-la au relâchement.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

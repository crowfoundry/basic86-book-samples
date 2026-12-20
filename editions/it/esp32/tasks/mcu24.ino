// B86-PARTS: lamp,button
// TODO: Correggi il confronto affinché la lampada segua davvero pressione e rilascio del pulsante.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

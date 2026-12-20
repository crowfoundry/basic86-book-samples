// B86-PARTS: lamp,button
// TODO: Repariere die Taster-Lampen-Entscheidung. Bei gedrücktem GPIO5 auf LOW müssen GPIO4 und LED an sein. Prüfe Eingang, Ausgang und sichtbare Lampe in dieser Reihenfolge.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

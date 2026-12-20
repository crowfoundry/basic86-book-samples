// B86-PARTS: lamp,button
// TODO: Enciende GPIO4 al pulsar el botón de GPIO5 y apágala al soltarlo.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

// B86-PARTS: lamp,button
// TODO: Corrige la comparación para que la lámpara siga realmente la pulsación y la liberación del botón.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

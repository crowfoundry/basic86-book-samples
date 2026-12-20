// B86-PARTS: lamp,button
// TODO: Configura GPIO5 con pull-up para leer HIGH cuando el botón esté suelto.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT);
}

void loop() {
  digitalWrite(4, digitalRead(5) == LOW);
  delay(5);
}

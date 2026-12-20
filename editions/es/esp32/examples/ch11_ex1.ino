// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
unsigned long anterior_ms = 0;
bool encendida = false;

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  unsigned long ahora_ms = millis();
  if (ahora_ms - anterior_ms >= 500) {
    anterior_ms = ahora_ms;
    encendida = !encendida;
    digitalWrite(4, encendida);
  }
  if (digitalRead(5) == LOW) {
    Serial.println("Pulsado");
  }
}

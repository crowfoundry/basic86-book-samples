// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
unsigned long precedente_ms = 0;
bool lampada_accesa = false;

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
  Serial.begin(115200);
}

void loop() {
  unsigned long adesso_ms = millis();
  if (adesso_ms - precedente_ms >= 500) {
    precedente_ms = adesso_ms;
    lampada_accesa = !lampada_accesa;
    digitalWrite(4, lampada_accesa);
  }
  if (digitalRead(5) == LOW) {
    Serial.println("Premuto");
  }
}

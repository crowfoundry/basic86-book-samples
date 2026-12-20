// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
unsigned long vorher_ms = 0;
bool lampe_an = false;

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
  Serial.begin(115200);
}

void loop() {
  unsigned long jetzt_ms = millis();
  if (jetzt_ms - vorher_ms >= 500) {
    vorher_ms = jetzt_ms;
    lampe_an = !lampe_an;
    digitalWrite(4, lampe_an);
  }
  if (digitalRead(5) == LOW) {
    Serial.println("Gedrückt");
  }
}

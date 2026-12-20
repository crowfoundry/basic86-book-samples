// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
unsigned long foregaende_ms = 0;
bool lampan_tand = false;

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
  Serial.begin(115200);
}

void loop() {
  unsigned long nu_ms = millis();
  if (nu_ms - foregaende_ms >= 500) {
    foregaende_ms = nu_ms;
    lampan_tand = !lampan_tand;
    digitalWrite(4, lampan_tand);
  }
  if (digitalRead(5) == LOW) {
    Serial.println("Nedtryckt");
  }
}

// B86-CIRCUIT: buzzer
// B86-PARTS: buzzer
void setup() {
  ledcAttach(6, 1000, 8);
  ledcWrite(6, 128);
}

void loop() {
}

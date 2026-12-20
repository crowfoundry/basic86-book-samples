// B86-PARTS: pwm
// B86-CIRCUIT: pwm
void setup() {
  ledcAttach(6, 1000, 8);
  ledcWrite(6, 128);
}

void loop() {
}

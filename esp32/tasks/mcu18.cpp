// B86-PARTS: servo
// TODO: Make the servo point to 90 degrees: use GPIO6, 50 Hz, 14-bit PWM and duty 1229. Watch the arm as well as the PWM values.
// B86-CIRCUIT: servo

void setup() {
  ledcAttach(6,50,14);
  ledcWrite(6,0);
}

void loop() {

}

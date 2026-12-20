// B86-PARTS: pwm
// TODO: Produci su GPIO6 PWM a 1000 Hz, otto bit e valore 128.
// B86-CIRCUIT: pwm

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

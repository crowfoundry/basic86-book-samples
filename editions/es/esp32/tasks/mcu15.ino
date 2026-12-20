// B86-PARTS: pwm
// TODO: Produce en GPIO6 PWM de 1000 Hz, ocho bits y valor 128.
// B86-CIRCUIT: pwm

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

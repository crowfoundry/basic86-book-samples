// B86-PARTS: pwm
// TODO: Drive the LED circuit on GPIO6 at 1000 Hz with eight-bit PWM duty 128. Inspect the waveform and the resulting brightness.
// B86-CIRCUIT: pwm

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

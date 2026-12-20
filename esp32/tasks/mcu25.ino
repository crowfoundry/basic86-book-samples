// B86-PARTS: buzzer
// TODO: Drive the passive buzzer on GPIO6 with 1000 Hz, eight-bit PWM at duty 128. Observe its vibration indicator and the waveform.
// B86-CIRCUIT: buzzer

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

// B86-PARTS: buzzer
// TODO: Comanda il buzzer passivo di GPIO6 con PWM a 1000 Hz, otto bit e valore 128.
// B86-CIRCUIT: buzzer

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

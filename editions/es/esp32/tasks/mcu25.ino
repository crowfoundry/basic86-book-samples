// B86-PARTS: buzzer
// TODO: Controla el zumbador pasivo de GPIO6 con PWM de 1000 Hz, ocho bits y valor 128.
// B86-CIRCUIT: buzzer

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

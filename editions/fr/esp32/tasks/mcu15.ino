// B86-PARTS: pwm
// TODO: Produis sur GPIO6 un PWM de 1000 Hz, huit bits et une valeur de 128.
// B86-CIRCUIT: pwm

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

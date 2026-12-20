// B86-PARTS: buzzer
// TODO: Commande le buzzer passif de GPIO6 avec un PWM de 1000 Hz, huit bits et une valeur de 128.
// B86-CIRCUIT: buzzer

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

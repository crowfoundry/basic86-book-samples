// B86-PARTS: servo
// TODO: Place le servomoteur à 90° avec GPIO6, 50 Hz, 14 bits et une valeur PWM de 1229.
// B86-CIRCUIT: servo

void setup() {
  ledcAttach(6,50,14);
  ledcWrite(6,0);
}

void loop() {

}

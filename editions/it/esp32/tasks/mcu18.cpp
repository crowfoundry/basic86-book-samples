// B86-PARTS: servo
// TODO: Porta il servomotore a 90° usando GPIO6, 50 Hz, 14 bit e valore PWM 1229.
// B86-CIRCUIT: servo

void setup() {
  ledcAttach(6,50,14);
  ledcWrite(6,0);
}

void loop() {

}

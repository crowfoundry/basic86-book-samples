// B86-PARTS: servo
// TODO: Sitúa el servomotor a 90° con GPIO6, 50 Hz, 14 bits y valor PWM 1229.
// B86-CIRCUIT: servo

void setup() {
  ledcAttach(6,50,14);
  ledcWrite(6,0);
}

void loop() {

}

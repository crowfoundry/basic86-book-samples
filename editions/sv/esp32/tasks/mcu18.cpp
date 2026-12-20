// B86-PARTS: servo
// TODO: Ställ servon på ungefär 90 grader: GPIO6, 50 Hz, 14-bitars PWM och värdet 1229. Följ både armen och PWM-värdena.
// B86-CIRCUIT: servo

void setup() {
  ledcAttach(6,50,14);
  ledcWrite(6,0);
}

void loop() {

}

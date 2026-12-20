// B86-PARTS: servo
// TODO: Novieto servo sviru aptuveni 90 grādu leņķī: GPIO6, 50 Hz, 14 bitu PWM un aizpildījums 1229. Vēro gan sviru, gan PWM vērtības.
// B86-CIRCUIT: servo

void setup() {
  ledcAttach(6,50,14);
  ledcWrite(6,0);
}

void loop() {

}

// B86-PARTS: buzzer
// TODO: Driv den passiva summern på GPIO6 med 1000 Hz, åtta bitars PWM och värdet 128. Följ vibrationsindikator och vågform.
// B86-CIRCUIT: buzzer

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

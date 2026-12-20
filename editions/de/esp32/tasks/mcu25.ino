// B86-PARTS: buzzer
// TODO: Steuere den passiven Summer an GPIO6 mit 1000 Hz, acht Bit PWM und Tastgradwert 128. Beobachte Schwingungsanzeige und Wellenform.
// B86-CIRCUIT: buzzer

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

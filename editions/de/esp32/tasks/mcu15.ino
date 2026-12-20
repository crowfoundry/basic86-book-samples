// B86-PARTS: pwm
// TODO: Steuere die LED-Schaltung an GPIO6 mit 1000 Hz, acht Bit und Tastgradwert 128. Prüfe Wellenform und sichtbare Helligkeit.
// B86-CIRCUIT: pwm

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

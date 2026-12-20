// B86-PARTS: servo
// TODO: Stelle den Servo auf ungefähr 90 Grad: GPIO6, 50 Hz, 14-Bit-PWM und Tastgradwert 1229. Beobachte Arm und PWM-Werte.
// B86-CIRCUIT: servo

void setup() {
  ledcAttach(6,50,14);
  ledcWrite(6,0);
}

void loop() {

}

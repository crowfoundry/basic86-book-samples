// B86-PARTS: pwm
// TODO: Driv GPIO6-lampkretsen med 1000 Hz och åtta bitars PWM-värde 128. Kontrollera vågform och synlig ljusstyrka.
// B86-CIRCUIT: pwm

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

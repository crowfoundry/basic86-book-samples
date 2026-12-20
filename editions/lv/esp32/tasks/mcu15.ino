// B86-PARTS: pwm
// TODO: Vadi GPIO6 diodes slēgumu ar 1000 Hz un astoņu bitu PWM aizpildījumu 128. Pārbaudi signāla formu un redzamo spilgtumu.
// B86-CIRCUIT: pwm

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

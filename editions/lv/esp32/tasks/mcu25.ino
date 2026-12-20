// B86-PARTS: buzzer
// TODO: Vadi pasīvo zummeri pie GPIO6 ar 1000 Hz, astoņu bitu PWM un aizpildījumu 128. Vēro vibrācijas indikatoru un signāla formu.
// B86-CIRCUIT: buzzer

void setup() {
  ledcAttach(6,1000,8);
  ledcWrite(6,0);
}

void loop() {

}

// B86-PARTS: lamp
// TODO: Lass die LED beim Start genau dreimal blinken und danach aus. Zu jedem Puls gehören ein Einschalten und ein Ausschalten.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  for (int i=0; i<2; i=i+1) {
    digitalWrite(4,HIGH);
    delay(20);
    digitalWrite(4,LOW);
    delay(20);
  }
}

void loop() {

}

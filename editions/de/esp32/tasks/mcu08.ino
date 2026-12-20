// B86-PARTS: lamp
// TODO: Rufe die Pulsfunktion mit 20 und danach 40 Millisekunden auf. Erzeuge so einen kurzen und einen längeren Puls und lass die Lampe aus.
// B86-CIRCUIT: basic
void impuls(int ms) {
  digitalWrite(4,HIGH);
  delay(ms);
  digitalWrite(4,LOW);
  delay(ms);
}
void setup() {
  pinMode(4,OUTPUT);
  impuls(20);
  // TODO
}

void loop() {

}

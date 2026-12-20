// B86-PARTS: lamp
// TODO: Chiama impulso prima con 20 millisecondi e poi con 40. Il secondo lampo deve durare il doppio del primo.
// B86-CIRCUIT: basic
void impulso(int ms) {
  digitalWrite(4,HIGH);
  delay(ms);
  digitalWrite(4,LOW);
  delay(ms);
}
void setup() {
  pinMode(4,OUTPUT);
  impulso(20);
  // TODO
}

void loop() {

}

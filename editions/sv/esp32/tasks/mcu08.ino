// B86-PARTS: lamp
// TODO: Anropa pulsfunktionen med 20 och sedan 40 millisekunder. Gör en kort och en längre puls och lämna lampan släckt.
// B86-CIRCUIT: basic
void puls(int ms) {
  digitalWrite(4,HIGH);
  delay(ms);
  digitalWrite(4,LOW);
  delay(ms);
}
void setup() {
  pinMode(4,OUTPUT);
  puls(20);
  // TODO
}

void loop() {

}

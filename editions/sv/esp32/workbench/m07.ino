// B86-PARTS: lamp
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
  puls(40);
}

void loop() {

}

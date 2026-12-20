// B86-PARTS: lamp
// B86-CIRCUIT: basic
void pulso(int ms) {
  digitalWrite(4,HIGH);
  delay(ms);
  digitalWrite(4,LOW);
  delay(ms);
}
void setup() {
  pinMode(4,OUTPUT);
  pulso(20);
  pulso(40);
}

void loop() {

}

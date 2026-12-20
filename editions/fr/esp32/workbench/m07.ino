// B86-PARTS: lamp
// B86-CIRCUIT: basic
void impulsion(int ms) {
  digitalWrite(4,HIGH);
  delay(ms);
  digitalWrite(4,LOW);
  delay(ms);
}
void setup() {
  pinMode(4,OUTPUT);
  impulsion(20);
  impulsion(40);
}

void loop() {

}

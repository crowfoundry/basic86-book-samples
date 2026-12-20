// B86-PARTS: lamp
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
  impulso(40);
}

void loop() {

}

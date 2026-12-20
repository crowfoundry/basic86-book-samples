// B86-PARTS: lamp
// B86-CIRCUIT: basic
void impulss(int ms) {
  digitalWrite(4,HIGH);
  delay(ms);
  digitalWrite(4,LOW);
  delay(ms);
}
void setup() {
  pinMode(4,OUTPUT);
  impulss(20);
  impulss(40);
}

void loop() {

}

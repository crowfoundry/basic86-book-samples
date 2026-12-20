// B86-PARTS: lamp
// TODO: Use pulse to produce a short pulse and then a longer pulse. Call it with 20 and 40 milliseconds, and finish with the lamp off.
// B86-CIRCUIT: basic
void pulse(int ms) {
  digitalWrite(4,HIGH);
  delay(ms);
  digitalWrite(4,LOW);
  delay(ms);
}
void setup() {
  pinMode(4,OUTPUT);
  pulse(20);
  // TODO
}

void loop() {

}

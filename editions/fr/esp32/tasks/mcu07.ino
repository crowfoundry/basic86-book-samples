// B86-PARTS: lamp
// TODO: Produis trois impulsions, puis laisse GPIO4 à LOW.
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

// B86-PARTS: lamp
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  for (int i=0; i<3; i=i+1) {
    digitalWrite(4,HIGH);
    delay(20);
    digitalWrite(4,LOW);
    delay(20);
  }
}

void loop() {

}

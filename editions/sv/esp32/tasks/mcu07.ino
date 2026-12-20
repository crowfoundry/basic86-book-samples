// B86-PARTS: lamp
// TODO: Blinka exakt tre gånger vid start och lämna lampan släckt. Varje puls behöver både en på- och en avinstruktion.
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

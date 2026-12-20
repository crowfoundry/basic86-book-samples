// B86-PARTS: lamp,pot
// B86-CIRCUIT: instrument

void setup() {
  pinMode(4,OUTPUT);
}

void loop() {
  int ravarde=analogRead(1);
  digitalWrite(4,ravarde<1800);
  delay(10);
}

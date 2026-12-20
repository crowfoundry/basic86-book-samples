// B86-PARTS: lamp,pot
// B86-CIRCUIT: instrument

void setup() {
  pinMode(4,OUTPUT);
}

void loop() {
  int grezzo=analogRead(1);
  digitalWrite(4,grezzo<1800);
  delay(10);
}

// B86-PARTS: lamp,pot
// TODO: Lies das Potenziometer an GPIO1. Unter 1800 schaltet GPIO4 ein, ab 1800 aus. Für den unteren Fall liefert der Test 900.
// B86-CIRCUIT: instrument

void setup() {
  pinMode(4,OUTPUT);
}

void loop() {
  int rohwert=analogRead(1);
  digitalWrite(4,rohwert>1800);
  delay(10);
}

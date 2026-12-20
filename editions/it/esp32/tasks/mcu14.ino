// B86-PARTS: lamp,pot
// TODO: Leggi il potenziometro di GPIO1 e accendi GPIO4 quando la lettura è minore di 1800.
// B86-CIRCUIT: instrument

void setup() {
  pinMode(4,OUTPUT);
}

void loop() {
  int grezzo=analogRead(1);
  digitalWrite(4,grezzo>1800);
  delay(10);
}

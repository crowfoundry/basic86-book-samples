// B86-PARTS: lamp,pot
// TODO: Lis le potentiomètre sur GPIO1 et allume GPIO4 lorsque la valeur est inférieure à 1800.
// B86-CIRCUIT: instrument

void setup() {
  pinMode(4,OUTPUT);
}

void loop() {
  int brut=analogRead(1);
  digitalWrite(4,brut>1800);
  delay(10);
}

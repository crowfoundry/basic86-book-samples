// B86-PARTS: lamp,pot
// TODO: Nolasi GPIO1 potenciometru. Zem 1800 ieslēdz GPIO4 diodi; pie 1800 vai vairāk izslēdz. Pārbaude zemā sliekšņa gadījumam dod 900.
// B86-CIRCUIT: instrument

void setup() {
  pinMode(4,OUTPUT);
}

void loop() {
  int neapstradats=analogRead(1);
  digitalWrite(4,neapstradats>1800);
  delay(10);
}

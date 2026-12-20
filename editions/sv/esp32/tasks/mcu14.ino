// B86-PARTS: lamp,pot
// TODO: Läs potentiometern på GPIO1. Under 1800 tänds GPIO4-lampan; vid 1800 eller mer släcks den. Testet ger 900 för fallet under gränsen.
// B86-CIRCUIT: instrument

void setup() {
  pinMode(4,OUTPUT);
}

void loop() {
  int ravarde=analogRead(1);
  digitalWrite(4,ravarde>1800);
  delay(10);
}

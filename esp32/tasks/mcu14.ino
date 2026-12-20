// B86-PARTS: lamp,pot
// TODO: Read the potentiometer on GPIO1. Light GPIO4 below 1800 counts; turn it off at 1800 or above. Test supplies 900 counts for the below-threshold case.
// B86-CIRCUIT: instrument

void setup() {
  pinMode(4,OUTPUT);
}

void loop() {
  int raw=analogRead(1);
  digitalWrite(4,raw>1800);
  delay(10);
}

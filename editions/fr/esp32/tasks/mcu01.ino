// B86-PARTS: lamp
// TODO: Allume la LED reliée à GPIO4, en gardant sa résistance et son retour à GND.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  digitalWrite(4, LOW);
}

void loop() {

}

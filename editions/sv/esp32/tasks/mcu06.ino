// B86-PARTS: lamp,button
// TODO: Ställ in GPIO5 med pull-up. Släppt knapp ska läsas som HIGH och lampan på GPIO4 ska vara släckt.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT);
}

void loop() {
  digitalWrite(4, digitalRead(5) == LOW);
  delay(5);
}

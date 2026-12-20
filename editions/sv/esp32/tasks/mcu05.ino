// B86-PARTS: lamp,button
// TODO: Tänd GPIO4-lampan medan knappen på GPIO5 hålls nere och släck vid släpp. I denna koppling betyder LOW nedtryckt.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

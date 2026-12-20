// B86-PARTS: lamp
// TODO: Skriv Välkommen exakt en gång vid programstart och lämna lampan tänd. Hälsningen får inte upprepas i loop.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  Serial.begin(115200);
  // TODO
  digitalWrite(4, HIGH);
}

void loop() {

}

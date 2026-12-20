// B86-PARTS:
// TODO: Gib über mehrere loop-Aufrufe hinweg 1, 2, 3 und weitere Zahlen aus. Behalte den Zähler zwischen den Aufrufen, statt jeweils bei null zu beginnen.
// B86-CIRCUIT: basic
int blitze = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  blitze = blitze;
  Serial.println(blitze);
  delay(100);
}

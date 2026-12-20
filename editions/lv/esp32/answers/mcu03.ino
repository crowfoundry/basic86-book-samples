// B86-PARTS:
// B86-CIRCUIT: basic
int uzliesmojumi = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  uzliesmojumi = uzliesmojumi + 1;
  Serial.println(uzliesmojumi);
  delay(100);
}

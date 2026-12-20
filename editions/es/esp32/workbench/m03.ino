// B86-PARTS:
// B86-CIRCUIT: basic
int destellos = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  destellos = destellos + 1;
  Serial.println(destellos);
  delay(100);
}

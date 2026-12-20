// B86-PARTS:
// B86-CIRCUIT: basic
int blitze = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  blitze = blitze + 1;
  Serial.println(blitze);
  delay(100);
}

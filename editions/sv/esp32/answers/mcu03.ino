// B86-PARTS:
// B86-CIRCUIT: basic
int blinkningar = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  blinkningar = blinkningar + 1;
  Serial.println(blinkningar);
  delay(100);
}

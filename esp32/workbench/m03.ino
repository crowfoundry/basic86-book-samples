// B86-PARTS:
// B86-CIRCUIT: basic
int flashes = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  flashes = flashes + 1;
  Serial.println(flashes);
  delay(100);
}

// B86-PARTS:
// TODO: Make the console count 1, 2, 3 and onward across repeated loop calls. Keep the count between calls instead of restarting at zero.
// B86-CIRCUIT: basic
int flashes = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  flashes = flashes;
  Serial.println(flashes);
  delay(100);
}

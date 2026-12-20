// B86-PARTS:
// TODO: Convert 375 on a scale from 0 to 1000 into a whole-number percentage. Print 37. Explain why the fractional part is absent.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  int raw = 375;
  Serial.println(raw / 1000 * 100);
}

void loop() {

}

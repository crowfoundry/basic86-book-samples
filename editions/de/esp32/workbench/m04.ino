// B86-PARTS:
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  int rohwert = 375;
  Serial.println(rohwert * 100 / 1000);
}

void loop() {

}

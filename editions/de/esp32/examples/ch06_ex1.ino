// B86-PARTS:
// B86-CIRCUIT: basic
int rohwert = 375;

void setup() {
  Serial.begin(115200);
  int prozent = rohwert * 100 / 1000;
  Serial.println(rohwert);
  Serial.println(prozent);
}

void loop() {
}

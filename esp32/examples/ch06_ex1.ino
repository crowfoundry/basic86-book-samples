// B86-PARTS:
// B86-CIRCUIT: basic
int raw = 375;

void setup() {
  Serial.begin(115200);
  int percent = raw * 100 / 1000;
  Serial.println(raw);
  Serial.println(percent);
}

void loop() {
}

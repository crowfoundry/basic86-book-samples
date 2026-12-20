// B86-PARTS:
// B86-CIRCUIT: basic
int grezzo = 375;

void setup() {
  Serial.begin(115200);
  int percentuale = grezzo * 100 / 1000;
  Serial.println(grezzo);
  Serial.println(percentuale);
}

void loop() {
}

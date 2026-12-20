// B86-PARTS:
// B86-CIRCUIT: basic
int neapstradats = 375;

void setup() {
  Serial.begin(115200);
  int procenti = neapstradats * 100 / 1000;
  Serial.println(neapstradats);
  Serial.println(procenti);
}

void loop() {
}

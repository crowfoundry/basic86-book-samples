// B86-PARTS:
// B86-CIRCUIT: basic
int ravarde = 375;

void setup() {
  Serial.begin(115200);
  int procent = ravarde * 100 / 1000;
  Serial.println(ravarde);
  Serial.println(procent);
}

void loop() {
}

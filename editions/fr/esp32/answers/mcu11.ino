// B86-PARTS:
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int precedent=4294967280u;
  unsigned int maintenant=20u;
  unsigned int ecoule=maintenant-precedent;
  Serial.println(ecoule);
}

void loop() {

}

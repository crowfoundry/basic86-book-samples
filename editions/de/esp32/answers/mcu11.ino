// B86-PARTS:
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int vorher=4294967280u;
  unsigned int jetzt=20u;
  unsigned int elapsed=jetzt-vorher;
  Serial.println(elapsed);
}

void loop() {

}

// B86-PARTS:
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int previous=4294967280u;
  unsigned int now=20u;
  unsigned int elapsed=now-previous;
  Serial.println(elapsed);
}

void loop() {

}

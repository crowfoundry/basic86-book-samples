// B86-PARTS:
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int ieprieksejais=4294967280u;
  unsigned int tagad=20u;
  unsigned int elapsed=tagad-ieprieksejais;
  Serial.println(elapsed);
}

void loop() {

}

// B86-PARTS:
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int foregaende=4294967280u;
  unsigned int nu=20u;
  unsigned int forfluten=nu-foregaende;
  Serial.println(forfluten);
}

void loop() {

}

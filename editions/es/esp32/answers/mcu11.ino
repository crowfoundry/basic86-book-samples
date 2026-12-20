// B86-PARTS:
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int anterior=4294967280u;
  unsigned int ahora=20u;
  unsigned int transcurrido=ahora-anterior;
  Serial.println(transcurrido);
}

void loop() {

}

// B86-PARTS:
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int precedente=4294967280u;
  unsigned int adesso=20u;
  unsigned int trascorso=adesso-precedente;
  Serial.println(trascorso);
}

void loop() {

}

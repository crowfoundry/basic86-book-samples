// B86-PARTS:
// TODO: Calcola il tempo trascorso anche quando il contatore temporale ritorna a zero.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int precedente=4294967280u;
  unsigned int adesso=20u;
  unsigned int trascorso=adesso;
  Serial.println(trascorso);
}

void loop() {

}

// B86-PARTS: lamp
// TODO: Llama a la misma función de pulso con dos duraciones distintas.
// B86-CIRCUIT: basic
void pulso(int ms) {
  digitalWrite(4,HIGH);
  delay(ms);
  digitalWrite(4,LOW);
  delay(ms);
}
void setup() {
  pinMode(4,OUTPUT);
  pulso(20);
  // TODO
}

void loop() {

}

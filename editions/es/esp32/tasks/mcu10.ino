// B86-PARTS: lamp,button
// TODO: Sigue leyendo el botón mientras la lámpara espera su siguiente cambio.
// B86-CIRCUIT: basic
unsigned long anterior=0;
int pulsos=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  unsigned long ahora=millis();
  if(ahora-anterior>=100) {
    anterior=ahora; pulsos=pulsos;
  }
  digitalWrite(4,digitalRead(5)==LOW);
  delay(1);
}

// B86-PARTS:
// TODO: Calcula el tiempo transcurrido incluso cuando el contador temporal vuelve a cero.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int anterior=4294967280u;
  unsigned int ahora=20u;
  unsigned int transcurrido=ahora;
  Serial.println(transcurrido);
}

void loop() {

}

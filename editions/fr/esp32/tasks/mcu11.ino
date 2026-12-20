// B86-PARTS:
// TODO: Calcule la durée écoulée correctement, même lorsque le compteur temporel revient à zéro.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int precedent=4294967280u;
  unsigned int maintenant=20u;
  unsigned int ecoule=maintenant;
  Serial.println(ecoule);
}

void loop() {

}

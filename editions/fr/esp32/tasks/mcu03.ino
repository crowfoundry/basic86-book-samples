// B86-PARTS:
// TODO: Fais afficher 1, 2, 3 et la suite dans le moniteur série. Augmente le compteur à chaque tour de loop et conserve sa valeur pour le tour suivant.
// B86-CIRCUIT: basic
int clignotements = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  clignotements = clignotements;
  Serial.println(clignotements);
  delay(100);
}

// B86-PARTS:
// TODO: Calcule le pourcentage entier correspondant à 375 sur une échelle de 0 à 1000.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  int brut = 375;
  Serial.println(brut / 1000 * 100);
}

void loop() {

}

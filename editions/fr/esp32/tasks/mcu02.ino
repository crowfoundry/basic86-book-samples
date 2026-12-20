// B86-PARTS: lamp
// TODO: Affiche Bienvenue une seule fois au démarrage et laisse la lampe allumée.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  Serial.begin(115200);
  // TODO
  digitalWrite(4, HIGH);
}

void loop() {

}

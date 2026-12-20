// B86-PARTS: lamp,button
// TODO: Corrige la comparaison pour que la lampe suive réellement l’appui et le relâchement du bouton.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

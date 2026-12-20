// B86-PARTS: lamp,button
// TODO: Configure GPIO5 avec un pull-up : le bouton relâché doit être lu HIGH.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT);
}

void loop() {
  digitalWrite(4, digitalRead(5) == LOW);
  delay(5);
}

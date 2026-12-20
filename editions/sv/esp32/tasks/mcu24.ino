// B86-PARTS: lamp,button
// TODO: Rätta beslutet mellan knapp och lampa. När GPIO5 trycks LOW ska GPIO4 och lampan vara på. Kontrollera ingång, utgång och synlig lampa i den ordningen.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

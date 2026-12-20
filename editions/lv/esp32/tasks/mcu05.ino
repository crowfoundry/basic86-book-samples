// B86-PARTS: lamp,button
// TODO: Nospiežot GPIO5 pogu, iededz GPIO4 diodi. Atlaižot pogu, izslēdz diodi. Šajā slēgumā nospiesta poga dod LOW.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

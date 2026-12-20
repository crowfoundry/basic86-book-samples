// B86-PARTS: lamp,button
// TODO: Tieni premuto il pulsante su GPIO5 per accendere il LED di GPIO4. Quando rilasci il pulsante, il LED deve spegnersi.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

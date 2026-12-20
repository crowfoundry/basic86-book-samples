// B86-PARTS: lamp,button
// TODO: Iestati GPIO5 režīmā INPUT_PULLUP. Kad poga ir atlaista, GPIO5 rāda HIGH, bet GPIO4 diode nedeg.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT);
}

void loop() {
  digitalWrite(4, digitalRead(5) == LOW);
  delay(5);
}

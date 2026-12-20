// B86-PARTS: lamp,button
// TODO: Richte GPIO5 mit Pull-up ein. Der losgelassene Taster muss HIGH lesen und die LED an GPIO4 muss aus sein.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT);
}

void loop() {
  digitalWrite(4, digitalRead(5) == LOW);
  delay(5);
}

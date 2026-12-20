// B86-PARTS: lamp,button
// TODO: Configure GPIO5 with its pull-up. With the button released, GPIO5 must read HIGH and the LED on GPIO4 must be off.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT);
}

void loop() {
  digitalWrite(4, digitalRead(5) == LOW);
  delay(5);
}

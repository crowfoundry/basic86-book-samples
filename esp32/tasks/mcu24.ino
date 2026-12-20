// B86-PARTS: lamp,button
// TODO: Repair the button-to-lamp decision. While GPIO5 is pressed LOW, GPIO4 and its LED must be on. Confirm the input, output pin and visible lamp in order.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

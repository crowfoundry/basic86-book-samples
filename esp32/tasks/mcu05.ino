// B86-PARTS: lamp,button
// TODO: While the button on GPIO5 is pressed, light the LED on GPIO4. Release it to turn the LED off. This button is pressed when its input reads LOW.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
}

void loop() {
  digitalWrite(4, digitalRead(5) == HIGH);
  delay(5);
}

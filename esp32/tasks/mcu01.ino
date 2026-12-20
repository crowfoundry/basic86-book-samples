// B86-PARTS: lamp
// TODO: Make the wired LED stay on. Configure GPIO4 as an output and set it HIGH. Check the LED as well as the pin reading.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  digitalWrite(4, LOW);
}

void loop() {

}

// B86-PARTS: lamp
// TODO: Print Welcome exactly once when the program starts, and leave the LED on. The word must not repeat in loop.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  Serial.begin(115200);
  // TODO
  digitalWrite(4, HIGH);
}

void loop() {

}

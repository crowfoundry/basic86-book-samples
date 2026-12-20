// B86-PARTS: lamp
// B86-CIRCUIT: basic
void pulse(int wait_ms) {
  digitalWrite(4, HIGH);
  delay(wait_ms);
  digitalWrite(4, LOW);
  delay(wait_ms);
}

void setup() {
  pinMode(4, OUTPUT);
  pulse(100);
  pulse(300);
}

void loop() {
}

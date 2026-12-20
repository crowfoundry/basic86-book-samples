// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
unsigned long previous_ms = 0;
bool lamp_on = false;

void setup() {
  pinMode(4, OUTPUT);
  pinMode(5, INPUT_PULLUP);
  Serial.begin(115200);
}

void loop() {
  unsigned long now_ms = millis();
  if (now_ms - previous_ms >= 500) {
    previous_ms = now_ms;
    lamp_on = !lamp_on;
    digitalWrite(4, lamp_on);
  }
  if (digitalRead(5) == LOW) {
    Serial.println("Pressed");
  }
}

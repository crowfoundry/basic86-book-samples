// B86-PARTS: lamp,pot
// B86-CIRCUIT: instrument
void setup() {
  pinMode(4, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  int ravarde = analogRead(1);
  Serial.println(ravarde);
  if (ravarde < 1800) {
    digitalWrite(4, HIGH);
  } else {
    digitalWrite(4, LOW);
  }
  delay(100);
}

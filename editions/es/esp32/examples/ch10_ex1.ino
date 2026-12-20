// B86-PARTS: lamp
// B86-CIRCUIT: basic
void setup() {
  pinMode(4, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  if (Serial.available() > 0) {
    int caracter = Serial.read();
    if (caracter == '1') digitalWrite(4, HIGH);
    if (caracter == '0') digitalWrite(4, LOW);
  }
}

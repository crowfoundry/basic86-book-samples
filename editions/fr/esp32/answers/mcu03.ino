// B86-PARTS:
// B86-CIRCUIT: basic
int clignotements = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  clignotements = clignotements + 1;
  Serial.println(clignotements);
  delay(100);
}

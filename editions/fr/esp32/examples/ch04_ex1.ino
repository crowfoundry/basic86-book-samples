// B86-PARTS: lamp
// B86-CIRCUIT: basic
void setup() {
  pinMode(4, OUTPUT);
  Serial.begin(115200);
  Serial.println("Prêt");
}

void loop() {
  digitalWrite(4, HIGH);
  Serial.println("Allumée");
  delay(200);
  digitalWrite(4, LOW);
  Serial.println("Éteinte");
  delay(200);
}

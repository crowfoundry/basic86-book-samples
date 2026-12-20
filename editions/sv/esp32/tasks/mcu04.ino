// B86-PARTS:
// TODO: Räkna om 375 på skalan 0–1000 till hela procent. Skriv 37 och förklara varför bråkdelen saknas.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  int ravarde = 375;
  Serial.println(ravarde / 1000 * 100);
}

void loop() {

}

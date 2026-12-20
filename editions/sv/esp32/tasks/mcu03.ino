// B86-PARTS:
// TODO: Skriv 1, 2, 3 och fortsätt räkna genom flera loopanrop. Behåll räknaren mellan anropen i stället för att börja om på noll.
// B86-CIRCUIT: basic
int blinkningar = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  blinkningar = blinkningar;
  Serial.println(blinkningar);
  delay(100);
}

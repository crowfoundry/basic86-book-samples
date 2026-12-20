// B86-PARTS:
// TODO: Läs level med reservvärde 40, acceptera bara 0–100 och försök spara 60. Skriv Sparat bara vid framgång. Starta om och läs tillbaka 60. Om skrivningen misslyckas ska programmet säga det.
// B86-CIRCUIT: basic
int starter=0;
void setup() {
  Serial.begin(115200);
  int inlast=preferencesGet("level",40);
  if(inlast<0 || inlast>100) inlast=40;
  Serial.println(inlast);
  if(preferencesPut("level",50)) {
    Serial.println("Sparat");
  } else {
    Serial.println("Kunde inte spara");
  }
  starter=starter+1;
}

void loop() {

}

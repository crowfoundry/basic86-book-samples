// B86-PARTS:
// B86-CIRCUIT: basic
int starter=0;
void setup() {
  Serial.begin(115200);
  int inlast=preferencesGet("level",40);
  if(inlast<0 || inlast>100) inlast=40;
  Serial.println(inlast);
  if(preferencesPut("level",60)) {
    Serial.println("Sparat");
  } else {
    Serial.println("Kunde inte spara");
  }
  starter=starter+1;
}

void loop() {

}

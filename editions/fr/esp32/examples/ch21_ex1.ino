// B86-PARTS:
// B86-CIRCUIT: basic
int demarrages=0;
void setup() {
  Serial.begin(115200);
  int charge=preferencesGet("level",40);
  if(charge<0 || charge>100) charge=40;
  Serial.println(charge);
  if(preferencesPut("level",60)) {
    Serial.println("Enregistré");
  } else {
    Serial.println("Échec de l’enregistrement");
  }
  demarrages=demarrages+1;
}

void loop() {

}

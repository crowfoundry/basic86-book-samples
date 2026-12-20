// B86-PARTS:
// B86-CIRCUIT: basic
int avvii=0;
void setup() {
  Serial.begin(115200);
  int caricato=preferencesGet("level",40);
  if(caricato<0 || caricato>100) caricato=40;
  Serial.println(caricato);
  if(preferencesPut("level",60)) {
    Serial.println("Salvato");
  } else {
    Serial.println("Salvataggio fallito");
  }
  avvii=avvii+1;
}

void loop() {

}

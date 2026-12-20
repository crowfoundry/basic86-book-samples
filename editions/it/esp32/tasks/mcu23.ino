// B86-PARTS:
// TODO: Leggi level. Se manca o è fuori dall’intervallo 0–100, usa 40. Prova a salvare 60 e annuncia il successo solo se la scrittura riesce. Dopo il riavvio rileggi il valore.
// B86-CIRCUIT: basic
int avvii=0;
void setup() {
  Serial.begin(115200);
  int caricato=preferencesGet("level",40);
  if(caricato<0 || caricato>100) caricato=40;
  Serial.println(caricato);
  if(preferencesPut("level",50)) {
    Serial.println("Salvato");
  } else {
    Serial.println("Salvataggio fallito");
  }
  avvii=avvii+1;
}

void loop() {

}

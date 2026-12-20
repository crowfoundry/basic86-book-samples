// B86-PARTS:
// TODO: Lies level mit Ersatzwert 40, akzeptiere nur 0–100 und versuche 60 zu speichern. Gib Gespeichert nur bei Erfolg aus. Lies nach Reset 60 zurück; bei Schreibfehlern melde den Fehlschlag.
// B86-CIRCUIT: basic
int starts=0;
void setup() {
  Serial.begin(115200);
  int geladen=preferencesGet("level",40);
  if(geladen<0 || geladen>100) geladen=40;
  Serial.println(geladen);
  if(preferencesPut("level",50)) {
    Serial.println("Gespeichert");
  } else {
    Serial.println("Speichern fehlgeschlagen");
  }
  starts=starts+1;
}

void loop() {

}

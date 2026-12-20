// B86-PARTS:
// B86-CIRCUIT: basic
int starts=0;
void setup() {
  Serial.begin(115200);
  int geladen=preferencesGet("level",40);
  if(geladen<0 || geladen>100) geladen=40;
  Serial.println(geladen);
  if(preferencesPut("level",60)) {
    Serial.println("Gespeichert");
  } else {
    Serial.println("Speichern fehlgeschlagen");
  }
  starts=starts+1;
}

void loop() {

}

// B86-PARTS:
// B86-CIRCUIT: basic
int boots=0;
void setup() {
  Serial.begin(115200);
  int loaded=preferencesGet("level",40);
  if(loaded<0 || loaded>100) loaded=40;
  Serial.println(loaded);
  if(preferencesPut("level",60)) {
    Serial.println("Saved");
  } else {
    Serial.println("Save failed");
  }
  boots=boots+1;
}

void loop() {

}

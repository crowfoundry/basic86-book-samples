// B86-PARTS:
// TODO: Read level with fallback 40, accept only 0–100, and attempt to save 60. Print Saved only on success. After the test reset, read back 60; failed-write cases must report failure.
// B86-CIRCUIT: basic
int boots=0;
void setup() {
  Serial.begin(115200);
  int loaded=preferencesGet("level",40);
  if(loaded<0 || loaded>100) loaded=40;
  Serial.println(loaded);
  if(preferencesPut("level",50)) {
    Serial.println("Saved");
  } else {
    Serial.println("Save failed");
  }
  boots=boots+1;
}

void loop() {

}

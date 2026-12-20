// B86-PARTS:
// B86-CIRCUIT: basic
int starti=0;
void setup() {
  Serial.begin(115200);
  int ieladets=preferencesGet("level",40);
  if(ieladets<0 || ieladets>100) ieladets=40;
  Serial.println(ieladets);
  if(preferencesPut("level",60)) {
    Serial.println("Saglabāts");
  } else {
    Serial.println("Saglabāt neizdevās");
  }
  starti=starti+1;
}

void loop() {

}

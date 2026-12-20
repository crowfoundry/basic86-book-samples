// B86-PARTS:
// TODO: Nolasi level ar rezerves vērtību 40, pieņem tikai 0–100 un mēģini saglabāt 60. Izdrukā Saglabāts tikai pēc panākuma. Pēc atiestatīšanas nolasi 60; neveiksmīgas rakstīšanas gadījumos ziņo par kļūmi.
// B86-CIRCUIT: basic
int starti=0;
void setup() {
  Serial.begin(115200);
  int ieladets=preferencesGet("level",40);
  if(ieladets<0 || ieladets>100) ieladets=40;
  Serial.println(ieladets);
  if(preferencesPut("level",50)) {
    Serial.println("Saglabāts");
  } else {
    Serial.println("Saglabāt neizdevās");
  }
  starti=starti+1;
}

void loop() {

}

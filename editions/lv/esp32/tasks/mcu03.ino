// B86-PARTS:
// TODO: Izdrukā 1, 2, 3 un turpini skaitīt nākamajos loop izsaukumos. Saglabā skaitītāju starp izsaukumiem, nevis katrreiz sāc no nulles.
// B86-CIRCUIT: basic
int uzliesmojumi = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  uzliesmojumi = uzliesmojumi;
  Serial.println(uzliesmojumi);
  delay(100);
}

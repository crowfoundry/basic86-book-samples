// B86-PARTS:
// TODO: Pārrēķini 375 no skalas 0–1000 veselos procentos. Izdrukā 37 un izskaidro, kāpēc cipari aiz komata pazūd.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  int neapstradats = 375;
  Serial.println(neapstradats / 1000 * 100);
}

void loop() {

}

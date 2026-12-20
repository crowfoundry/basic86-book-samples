// B86-PARTS:
// TODO: Wandle 375 auf der Skala 0–1000 in ganze Prozent um. Gib 37 aus und erkläre, weshalb der Bruchteil fehlt.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  int rohwert = 375;
  Serial.println(rohwert / 1000 * 100);
}

void loop() {

}

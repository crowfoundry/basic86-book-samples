// B86-PARTS:
// TODO: Calcola la percentuale intera di 375 su una scala da 0 a 1000.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  int grezzo = 375;
  Serial.println(grezzo / 1000 * 100);
}

void loop() {

}

// B86-PARTS:
// TODO: Berechne die vergangene Zeit über den Umlauf des vorzeichenlosen Zählers auf null. Zwischen den vorgegebenen Zeiten liegen 36 Millisekunden; gib 36 aus.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int vorher=4294967280u;
  unsigned int jetzt=20u;
  unsigned int elapsed=jetzt;
  Serial.println(elapsed);
}

void loop() {

}

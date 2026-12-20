// B86-PARTS: lamp
// TODO: Lass die angeschlossene LED dauerhaft leuchten. Richte GPIO4 als Ausgang ein und setze ihn HIGH. Prüfe LED und Pinpegel.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  digitalWrite(4, LOW);
}

void loop() {

}

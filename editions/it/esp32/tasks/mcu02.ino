// B86-PARTS: lamp
// TODO: Mostra Benvenuto una sola volta all’avvio e lascia accesa la lampada.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  Serial.begin(115200);
  // TODO
  digitalWrite(4, HIGH);
}

void loop() {

}

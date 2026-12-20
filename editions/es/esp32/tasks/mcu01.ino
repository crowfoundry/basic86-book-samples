// B86-PARTS: lamp
// TODO: Enciende el LED de GPIO4 conservando su resistencia y el retorno a GND.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  digitalWrite(4, LOW);
}

void loop() {

}

// B86-PARTS: lamp
// TODO: Gib beim Programmstart genau einmal Willkommen aus und lass die LED an. Die Begrüßung darf sich in loop nicht wiederholen.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  Serial.begin(115200);
  // TODO
  digitalWrite(4, HIGH);
}

void loop() {

}

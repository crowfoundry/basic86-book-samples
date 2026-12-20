// B86-PARTS: lamp
// TODO: Iededz pieslēgto diodi. Iestati GPIO4 izvades režīmā un dod tam līmeni HIGH. Pārbaudi, vai diode deg un izvads rāda HIGH.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  digitalWrite(4, LOW);
}

void loop() {

}

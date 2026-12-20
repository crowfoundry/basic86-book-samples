// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
unsigned long precedent=0;
int battements=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  unsigned long maintenant=millis();
  if(maintenant-precedent>=100) {
    precedent=maintenant; battements=battements+1;
  }
  digitalWrite(4,digitalRead(5)==LOW);
  delay(1);
}

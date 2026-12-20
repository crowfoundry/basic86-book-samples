// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
unsigned long precedente=0;
int battiti=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  unsigned long adesso=millis();
  if(adesso-precedente>=100) {
    precedente=adesso; battiti=battiti+1;
  }
  digitalWrite(4,digitalRead(5)==LOW);
  delay(1);
}

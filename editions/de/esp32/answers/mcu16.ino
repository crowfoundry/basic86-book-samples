// B86-PARTS: button
// B86-CIRCUIT: basic
volatile int flanken=0;
void bei_flanke(){flanken=flanken+1;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,bei_flanke,FALLING);
}

void loop() {
  delay(1);
}

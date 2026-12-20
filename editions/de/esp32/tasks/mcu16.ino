// B86-PARTS: button
// TODO: Zähle den vorgegebenen Druck mit einem Interrupt an GPIO5. Der Test liefert einen Wechsel HIGH nach LOW; der Flankenzähler muss 1 ergeben.
// B86-CIRCUIT: basic
volatile int flanken=0;
void bei_flanke(){flanken=flanken;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,bei_flanke,FALLING);
}

void loop() {
  delay(1);
}

// B86-PARTS: button
// TODO: Räkna det givna trycket med ett avbrott på GPIO5. Testet ger en övergång HIGH till LOW; flankräknaren ska bli 1.
// B86-CIRCUIT: basic
volatile int flanker=0;
void vid_flank(){flanker=flanker;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,vid_flank,FALLING);
}

void loop() {
  delay(1);
}

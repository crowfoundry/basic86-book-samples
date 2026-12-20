// B86-PARTS: button
// B86-CIRCUIT: basic
volatile int flanker=0;
void vid_flank(){flanker=flanker+1;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,vid_flank,FALLING);
}

void loop() {
  delay(1);
}

// B86-PARTS: button
// B86-CIRCUIT: basic
volatile int fronts=0;
void sur_front(){fronts=fronts+1;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,sur_front,FALLING);
}

void loop() {
  delay(1);
}

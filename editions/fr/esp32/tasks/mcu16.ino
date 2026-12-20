// B86-PARTS: button
// TODO: Compte le front HIGH vers LOW fourni sur GPIO5 avec la fonction d’interruption.
// B86-CIRCUIT: basic
volatile int fronts=0;
void sur_front(){fronts=fronts;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,sur_front,FALLING);
}

void loop() {
  delay(1);
}

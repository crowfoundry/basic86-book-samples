// B86-PARTS: button
// TODO: Conta il fronte da HIGH a LOW di GPIO5 con la funzione di interrupt.
// B86-CIRCUIT: basic
volatile int fronti=0;
void al_fronte(){fronti=fronti;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,al_fronte,FALLING);
}

void loop() {
  delay(1);
}

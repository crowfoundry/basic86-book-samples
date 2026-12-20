// B86-PARTS: button
// B86-CIRCUIT: basic
volatile int fronti=0;
void al_fronte(){fronti=fronti+1;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,al_fronte,FALLING);
}

void loop() {
  delay(1);
}

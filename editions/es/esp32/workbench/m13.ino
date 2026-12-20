// B86-PARTS: button
// B86-CIRCUIT: basic
volatile int flancos=0;
void al_flanco(){flancos=flancos+1;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,al_flanco,FALLING);
}

void loop() {
  delay(1);
}

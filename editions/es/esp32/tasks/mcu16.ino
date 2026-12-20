// B86-PARTS: button
// TODO: Cuenta el flanco de HIGH a LOW de GPIO5 mediante la función de interrupción.
// B86-CIRCUIT: basic
volatile int flancos=0;
void al_flanco(){flancos=flancos;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,al_flanco,FALLING);
}

void loop() {
  delay(1);
}

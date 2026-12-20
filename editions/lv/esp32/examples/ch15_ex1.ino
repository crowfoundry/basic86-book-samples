// B86-PARTS: button
// B86-CIRCUIT: basic
volatile int fronti=0;
void apstradat_frontu(){fronti=fronti+1;}
void setup() {
  pinMode(5,INPUT_PULLUP);
  attachInterrupt(5,apstradat_frontu,FALLING);
}

void loop() {
  delay(1);
}

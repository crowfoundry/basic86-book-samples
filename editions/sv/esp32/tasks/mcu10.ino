// B86-PARTS: lamp,button
// TODO: Fortsätt räkna timersteg medan lampan följer knappen. Testet trycker ned knappen; lampan ska vara tänd och timerräknaren nå minst fem.
// B86-CIRCUIT: basic
unsigned long foregaende=0;
int slag=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  unsigned long nu=millis();
  if(nu-foregaende>=100) {
    foregaende=nu; slag=slag;
  }
  digitalWrite(4,digitalRead(5)==LOW);
  delay(1);
}

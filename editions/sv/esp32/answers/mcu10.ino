// B86-PARTS: lamp,button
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
    foregaende=nu; slag=slag+1;
  }
  digitalWrite(4,digitalRead(5)==LOW);
  delay(1);
}

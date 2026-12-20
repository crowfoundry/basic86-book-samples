// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
bool senaste_ra=false;
bool stabil=false;
bool tand=false;
unsigned long andrad=0;
int godkanda=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  bool ravarde=digitalRead(5)==LOW;
  unsigned long nu=millis();
  if(ravarde!=senaste_ra) {senaste_ra=ravarde;
    andrad=nu;}
  if(nu-andrad>=30 && ravarde!=stabil) {
    stabil=ravarde;
    if(stabil) {tand=!tand; godkanda=godkanda+1;}
  }
  digitalWrite(4,tand);
  if(Serial.available()>0) {
    int ch=Serial.read();
    Serial.println(ch);
  }
  delay(1);
}

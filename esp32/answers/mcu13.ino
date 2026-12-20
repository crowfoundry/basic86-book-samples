// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
bool last_raw=false;
bool stable=false;
bool on=false;
unsigned long changed=0;
int accepted=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  bool raw=digitalRead(5)==LOW;
  unsigned long now=millis();
  if(raw!=last_raw) {last_raw=raw; changed=now;}
  if(now-changed>=30 && raw!=stable) {
    stable=raw;
    if(stable) {on=!on; accepted=accepted+1;}
  }
  digitalWrite(4,on);
  if(Serial.available()>0) {
    int ch=Serial.read();
    Serial.println(ch);
  }
  delay(1);
}

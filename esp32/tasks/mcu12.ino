// B86-PARTS: lamp,button
// TODO: Turn one bouncing button press into one accepted press. The supplied test changes the raw input several times; accepted must finish at 1 and the lamp must be on.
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
    if(stable) {on=!on; accepted=accepted;}
  }
  digitalWrite(4,on);
  delay(1);
}

// B86-PARTS: lamp
// TODO: Tänd lampan först efter hela kommandot on och radslut. Avvisa en för lång rad och acceptera nästa giltiga kommando därefter.
// B86-CIRCUIT: basic
char text[8];
int anvanda=0;
bool for_langt=false;
void setup() {
  pinMode(4,OUTPUT);
  Serial.begin(115200);
}

void loop() {
  while(Serial.available()>0) {
    int ch=Serial.read();
    if(ch==10) {
      if(!for_langt && anvanda==2 && text[0]=='o' &&
        text[1]=='x') digitalWrite(4,HIGH);
      anvanda=0;for_langt=false;
    } else if(anvanda<7) {
      text[anvanda]=ch;anvanda=anvanda+1;
    } else {for_langt=true;}
  }
  delay(1);
}

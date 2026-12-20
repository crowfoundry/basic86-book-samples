// B86-PARTS: lamp
// B86-CIRCUIT: basic
char text[8];
int belegt=0;
bool ueberlauf=false;
void setup() {
  pinMode(4,OUTPUT);
  Serial.begin(115200);
}

void loop() {
  while(Serial.available()>0) {
    int zeichen=Serial.read();
    if(zeichen==10) {
      if(!ueberlauf && belegt==2 && text[0]=='o' &&
        text[1]=='n') digitalWrite(4,HIGH);
      belegt=0;ueberlauf=false;
    } else if(belegt<7) {
      text[belegt]=zeichen;belegt=belegt+1;
    } else {ueberlauf=true;}
  }
  delay(1);
}

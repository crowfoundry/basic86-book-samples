// B86-PARTS: lamp
// B86-CIRCUIT: basic
char text[8];
int used=0;
bool overflow=false;
void setup() {
  pinMode(4,OUTPUT);
  Serial.begin(115200);
}

void loop() {
  while(Serial.available()>0) {
    int ch=Serial.read();
    if(ch==10) {
      if(!overflow && used==2 && text[0]=='o' &&
        text[1]=='n') digitalWrite(4,HIGH);
      used=0;overflow=false;
    } else if(used<7) {
      text[used]=ch;used=used+1;
    } else {overflow=true;}
  }
  delay(1);
}

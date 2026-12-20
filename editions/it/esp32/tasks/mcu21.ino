// B86-PARTS: lamp
// TODO: Accetta la riga on completa; rifiuta una riga troppo lunga e accetta il comando corretto successivo.
// B86-CIRCUIT: basic
char testo[8];
int usati=0;
bool eccesso=false;
void setup() {
  pinMode(4,OUTPUT);
  Serial.begin(115200);
}

void loop() {
  while(Serial.available()>0) {
    int ch=Serial.read();
    if(ch==10) {
      if(!eccesso && usati==2 && testo[0]=='o' &&
        testo[1]=='x') digitalWrite(4,HIGH);
      usati=0;eccesso=false;
    } else if(usati<7) {
      testo[usati]=ch;usati=usati+1;
    } else {eccesso=true;}
  }
  delay(1);
}

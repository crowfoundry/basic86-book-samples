// B86-PARTS: lamp
// TODO: Ieslēdz diodi tikai pēc pilnas komandas on un rindas beigām. Atmet pārāk garu komandu un pēc tam pareizi pieņem nākamo derīgo.
// B86-CIRCUIT: basic
char teksts[8];
int aiznemts=0;
bool parpilde=false;
void setup() {
  pinMode(4,OUTPUT);
  Serial.begin(115200);
}

void loop() {
  while(Serial.available()>0) {
    int rakstzime=Serial.read();
    if(rakstzime==10) {
      if(!parpilde && aiznemts==2 && teksts[0]=='o' &&
        teksts[1]=='x') digitalWrite(4,HIGH);
      aiznemts=0;parpilde=false;
    } else if(aiznemts<7) {
      teksts[aiznemts]=rakstzime;aiznemts=aiznemts+1;
    } else {parpilde=true;}
  }
  delay(1);
}

// B86-PARTS: lamp
// TODO: Acepta la línea on completa; rechaza una línea demasiado larga y acepta la próxima orden correcta.
// B86-CIRCUIT: basic
char texto[8];
int usados=0;
bool exceso=false;
void setup() {
  pinMode(4,OUTPUT);
  Serial.begin(115200);
}

void loop() {
  while(Serial.available()>0) {
    int caracter=Serial.read();
    if(caracter==10) {
      if(!exceso && usados==2 && texto[0]=='o' &&
        texto[1]=='x') digitalWrite(4,HIGH);
      usados=0;exceso=false;
    } else if(usados<7) {
      texto[usados]=caracter;usados=usados+1;
    } else {exceso=true;}
  }
  delay(1);
}

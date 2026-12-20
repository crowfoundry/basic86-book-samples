// B86-PARTS: lamp
// TODO: Accepte la ligne on complète ; rejette une ligne trop longue et accepte la prochaine commande correcte.
// B86-CIRCUIT: basic
char texte[8];
int utilises=0;
bool debordement=false;
void setup() {
  pinMode(4,OUTPUT);
  Serial.begin(115200);
}

void loop() {
  while(Serial.available()>0) {
    int caractere=Serial.read();
    if(caractere==10) {
      if(!debordement && utilises==2 && texte[0]=='o'
        &&
        texte[1]=='x') digitalWrite(4,HIGH);
      utilises=0;debordement=false;
    } else if(utilises<7) {
      texte[utilises]=caractere;utilises=utilises+1;
    } else {debordement=true;}
  }
  delay(1);
}

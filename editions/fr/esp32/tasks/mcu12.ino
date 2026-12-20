// B86-PARTS: lamp,button
// TODO: Compte un seul appui accepté malgré les changements rapides de la trace de rebond.
// B86-CIRCUIT: basic
bool dernier_brut=false;
bool stable=false;
bool allumee=false;
unsigned long changement=0;
int acceptes=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  bool brut=digitalRead(5)==LOW;
  unsigned long maintenant=millis();
  if(brut!=dernier_brut) {dernier_brut=brut;
    changement=maintenant;}
  if(maintenant-changement>=30 && brut!=stable) {
    stable=brut;
    if(stable) {allumee=!allumee; acceptes=acceptes;}
  }
  digitalWrite(4,allumee);
  delay(1);
}

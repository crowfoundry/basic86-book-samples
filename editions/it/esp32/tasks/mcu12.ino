// B86-PARTS: lamp,button
// TODO: Conta una sola pressione accettata nonostante i cambiamenti rapidi della traccia di rimbalzo.
// B86-CIRCUIT: basic
bool ultimo_grezzo=false;
bool stabile=false;
bool acceso=false;
unsigned long cambiato=0;
int accettati=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  bool grezzo=digitalRead(5)==LOW;
  unsigned long adesso=millis();
  if(grezzo!=ultimo_grezzo) {ultimo_grezzo=grezzo;
    cambiato=adesso;}
  if(adesso-cambiato>=30 && grezzo!=stabile) {
    stabile=grezzo;
    if(stabile) {acceso=!acceso; accettati=accettati;}
  }
  digitalWrite(4,acceso);
  delay(1);
}

// B86-PARTS: lamp,button
// TODO: Continua a ricevere i caratteri seriali mentre filtri i rimbalzi del pulsante.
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
    if(stabile) {acceso=!acceso; accettati=accettati+1;
      }
  }
  digitalWrite(4,acceso);
  if(Serial.available()>0) {
    int ch=Serial.read();
    // TODO
  }
  delay(1);
}

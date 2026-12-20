// B86-PARTS: lamp,button
// TODO: Sigue recibiendo caracteres serie mientras filtras los rebotes del botón.
// B86-CIRCUIT: basic
bool ultimo_bruto=false;
bool estable=false;
bool encendida=false;
unsigned long cambio=0;
int aceptados=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  bool bruto=digitalRead(5)==LOW;
  unsigned long ahora=millis();
  if(bruto!=ultimo_bruto) {ultimo_bruto=bruto;
    cambio=ahora;}
  if(ahora-cambio>=30 && bruto!=estable) {
    estable=bruto;
    if(estable) {encendida=!encendida;
      aceptados=aceptados+1;}
  }
  digitalWrite(4,encendida);
  if(Serial.available()>0) {
    int caracter=Serial.read();
    // TODO
  }
  delay(1);
}

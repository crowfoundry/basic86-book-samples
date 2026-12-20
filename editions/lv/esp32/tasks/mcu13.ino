// B86-PARTS: lamp,button
// TODO: Saglabā atlēcienu filtrēšanu un vienlaikus nolasi saņemto jautājuma zīmi. Pārbaude gaida vienu pieņemtu nospiedienu, ieslēgtu diodi un izdrukātu baita vērtību 63.
// B86-CIRCUIT: basic
bool pedejais_neapstradats=false;
bool stabils=false;
bool ieslegta=false;
unsigned long mainits=0;
int pienemts=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  bool neapstradats=digitalRead(5)==LOW;
  unsigned long tagad=millis();
  if(neapstradats!=pedejais_neapstradats) {
    pedejais_neapstradats=neapstradats; mainits=tagad;}
  if(tagad-mainits>=30 && neapstradats!=stabils) {
    stabils=neapstradats;
    if(stabils) {ieslegta=!ieslegta;
      pienemts=pienemts+1;}
  }
  digitalWrite(4,ieslegta);
  if(Serial.available()>0) {
    int rakstzime=Serial.read();
    // TODO
  }
  delay(1);
}

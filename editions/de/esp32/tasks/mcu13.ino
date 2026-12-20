// B86-PARTS: lamp,button
// TODO: Entprelle weiter und lies gleichzeitig das empfangene Fragezeichen. Der Test erwartet einen angenommenen Druck, eine leuchtende LED und den ausgegebenen Bytewert 63.
// B86-CIRCUIT: basic
bool letzter_rohwert=false;
bool stabil=false;
bool an=false;
unsigned long geaendert=0;
int angenommen=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  bool rohwert=digitalRead(5)==LOW;
  unsigned long jetzt=millis();
  if(rohwert!=letzter_rohwert) {
    letzter_rohwert=rohwert; geaendert=jetzt;}
  if(jetzt-geaendert>=30 && rohwert!=stabil) {
    stabil=rohwert;
    if(stabil) {an=!an; angenommen=angenommen+1;}
  }
  digitalWrite(4,an);
  if(Serial.available()>0) {
    int zeichen=Serial.read();
    // TODO
  }
  delay(1);
}

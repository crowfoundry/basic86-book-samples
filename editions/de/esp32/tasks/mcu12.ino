// B86-PARTS: lamp,button
// TODO: Mache aus einem prellenden Tastendruck genau einen angenommenen Druck. Am Testende muss der Annahmezähler 1 sein und die LED leuchten.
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
    if(stabil) {an=!an; angenommen=angenommen;}
  }
  digitalWrite(4,an);
  delay(1);
}

// B86-PARTS: lamp,button,pot,sensor,display
// TODO: Zeige den Sensorwert im oberen OLED-Balken und die Reglergrenze darunter. Schalte die Lampe ein, wenn der Sensor die Grenze erreicht oder der Taster gedrückt ist. Die Bedienung muss ansprechbar bleiben, während sich die Anzeige alle 100 Millisekunden erneuert.
// B86-CIRCUIT: instrument
unsigned long gemessen=0;
int messwert=0;
int schwelle=0;
int sensor=0;
void balken_zeichnen(int seite,int breite) {
  Wire.beginTransmission(0x3C);
  Wire.write(0);Wire.write(0xB0+seite);
  Wire.write(0);Wire.write(0x12);
  Wire.endTransmission();
  Wire.beginTransmission(0x3C);
  Wire.write(0x40);
  for(int spalte=0;spalte<64;spalte=spalte+1) {
    Wire.write(spalte<breite ? 0x7E : 0);
  }
  Wire.endTransmission();
}

void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
  Serial.begin(115200);
  Wire.begin(8,9);
}

void loop() {
  unsigned long jetzt=millis();
  if(jetzt-gemessen>=100) {
    gemessen=jetzt;
    messwert=0;
    schwelle=messwert*100/4095;
    Wire.beginTransmission(0x48);
    Wire.write(0);
    Wire.endTransmission();
    Wire.requestFrom(0x48,1);
    sensor=Wire.read();
    Serial.println(messwert);
    balken_zeichnen(2,sensor*64/100);
    balken_zeichnen(4,messwert*64/4095);
  }
  bool gedrueckt=digitalRead(5)==LOW;
  digitalWrite(4,gedrueckt || sensor>=schwelle);
  delay(1);
}

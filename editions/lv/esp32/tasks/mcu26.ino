// B86-PARTS: lamp,button,pot,sensor,display
// TODO: OLED augšējā joslā parādi sensora mērījumu, apakšējā — ar regulatoru izvēlēto slieksni. Iededz lampiņu, ja mērījums sasniedz slieksni vai kāds nospiež pogu. Pogai jāreaģē uzreiz. Ekrānu atjauno ik pēc 100 ms.
// B86-CIRCUIT: instrument
unsigned long merits=0;
int merijums=0;
int slieksnis=0;
int sensors=0;
void zimet_joslu(int lapa,int platums) {
  Wire.beginTransmission(0x3C);
  Wire.write(0);Wire.write(0xB0+lapa);
  Wire.write(0);Wire.write(0x12);
  Wire.endTransmission();
  Wire.beginTransmission(0x3C);
  Wire.write(0x40);
  for(int kolonna=0;kolonna<64;kolonna=kolonna+1) {
    Wire.write(kolonna<platums ? 0x7E : 0);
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
  unsigned long tagad=millis();
  if(tagad-merits>=100) {
    merits=tagad;
    merijums=0;
    slieksnis=merijums*100/4095;
    Wire.beginTransmission(0x48);
    Wire.write(0);
    Wire.endTransmission();
    Wire.requestFrom(0x48,1);
    sensors=Wire.read();
    Serial.println(merijums);
    zimet_joslu(2,sensors*64/100);
    zimet_joslu(4,merijums*64/4095);
  }
  bool nospiests=digitalRead(5)==LOW;
  digitalWrite(4,nospiests || sensors>=slieksnis);
  delay(1);
}

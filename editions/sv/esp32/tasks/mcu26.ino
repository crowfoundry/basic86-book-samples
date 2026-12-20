// B86-PARTS: lamp,button,pot,sensor,display
// TODO: Visa sensorvärdet i den övre OLED-stapeln och rattens gränsvärde nedanför. Tänd lampan när sensorn når gränsen eller knappen trycks ned. Behåll snabb knappreaktion medan skärmen uppdateras var hundrade millisekund.
// B86-CIRCUIT: instrument
unsigned long samplade=0;
int matvarde=0;
int gransvarde=0;
int sensor=0;
void rita_stapel(int sida,int bredd) {
  Wire.beginTransmission(0x3C);
  Wire.write(0);Wire.write(0xB0+sida);
  Wire.write(0);Wire.write(0x12);
  Wire.endTransmission();
  Wire.beginTransmission(0x3C);
  Wire.write(0x40);
  for(int kolumn=0;kolumn<64;kolumn=kolumn+1) {
    Wire.write(kolumn<bredd ? 0x7E : 0);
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
  unsigned long nu=millis();
  if(nu-samplade>=100) {
    samplade=nu;
    matvarde=0;
    gransvarde=matvarde*100/4095;
    Wire.beginTransmission(0x48);
    Wire.write(0);
    Wire.endTransmission();
    Wire.requestFrom(0x48,1);
    sensor=Wire.read();
    Serial.println(matvarde);
    rita_stapel(2,sensor*64/100);
    rita_stapel(4,matvarde*64/4095);
  }
  bool nedtryckt=digitalRead(5)==LOW;
  digitalWrite(4,nedtryckt || sensor>=gransvarde);
  delay(1);
}

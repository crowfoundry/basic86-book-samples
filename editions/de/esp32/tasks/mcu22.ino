// B86-PARTS: display
// TODO: Sende Befehle und 64 Bytes 0x7E an das OLED mit Adresse 0x3C. Zeichne ab Spalte 32 auf Seite drei einen Balken von 64 × 6 Pixeln.
// B86-CIRCUIT: i2c

void setup() {
  Wire.begin(9,8);
  Wire.beginTransmission(0x3C);
  Wire.write(0);
  Wire.write(0xB3);
  Wire.write(0);
  Wire.write(0x12);
  Wire.endTransmission();
  Wire.beginTransmission(0x3C);
  Wire.write(0x40);
  for(int spalte=0;spalte<64;spalte=spalte+1) {
    Wire.write(0x7E);
  }
  Wire.endTransmission();
}

void loop() {

}

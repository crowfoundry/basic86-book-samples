// B86-PARTS: display
// B86-CIRCUIT: i2c

void setup() {
  Wire.begin(8,9);
  Wire.beginTransmission(0x3C);
  Wire.write(0);
  Wire.write(0xB3);
  Wire.write(0);
  Wire.write(0x12);
  Wire.endTransmission();
  Wire.beginTransmission(0x3C);
  Wire.write(0x40);
  for(int colonne=0;colonne<64;colonne=colonne+1) {
    Wire.write(0x7E);
  }
  Wire.endTransmission();
}

void loop() {

}

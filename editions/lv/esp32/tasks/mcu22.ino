// B86-PARTS: display
// TODO: Nosūti OLED displejam adresē 0x3C komandas un 64 baitus 0x7E. Uzzīmē 64 × 6 pikseļu joslu no kolonnas 32 lapā ar indeksu 3.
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
  for(int kolonna=0;kolonna<64;kolonna=kolonna+1) {
    Wire.write(0x7E);
  }
  Wire.endTransmission();
}

void loop() {

}

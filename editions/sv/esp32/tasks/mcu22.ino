// B86-PARTS: display
// TODO: Skicka kommandon och 64 byte 0x7E till OLED-displayen på 0x3C. Rita en stapel på 64 × 6 pixlar från kolumn 32 på sida tre.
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
  for(int kolumn=0;kolumn<64;kolumn=kolumn+1) {
    Wire.write(0x7E);
  }
  Wire.endTransmission();
}

void loop() {

}

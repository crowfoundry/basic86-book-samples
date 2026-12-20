// B86-PARTS: display
// TODO: Draw a 64-column bar on the OLED at I2C address 0x3C. Start at column 32, page 3; send 64 pixel bytes of 0x7E so the six-pixel-high bar is easy to see.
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
  for(int column=0;column<64;column=column+1) {
    Wire.write(0x7E);
  }
  Wire.endTransmission();
}

void loop() {

}

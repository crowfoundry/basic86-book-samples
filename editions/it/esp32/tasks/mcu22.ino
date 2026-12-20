// B86-PARTS: display
// TODO: Disegna una barra di 64 colonne con 0x7E sulla pagina 3 dell’OLED, iniziando dalla colonna 32.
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
  for(int colonna=0;colonna<64;colonna=colonna+1) {
    Wire.write(0x7E);
  }
  Wire.endTransmission();
}

void loop() {

}

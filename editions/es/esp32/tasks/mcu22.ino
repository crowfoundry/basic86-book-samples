// B86-PARTS: display
// TODO: Dibuja una barra de 64 columnas con 0x7E en la página 3 del OLED, empezando en la columna 32.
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
  for(int columna=0;columna<64;columna=columna+1) {
    Wire.write(0x7E);
  }
  Wire.endTransmission();
}

void loop() {

}

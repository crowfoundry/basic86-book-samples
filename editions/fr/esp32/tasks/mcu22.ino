// B86-PARTS: display
// TODO: Dessine une barre de 64 colonnes avec 0x7E sur la page 3 de l’OLED, à partir de la colonne 32.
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
  for(int colonne=0;colonne<64;colonne=colonne+1) {
    Wire.write(0x7E);
  }
  Wire.endTransmission();
}

void loop() {

}

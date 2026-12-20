// B86-PARTS: sensor
// TODO: Lis le registre zéro du capteur alimenté à l’adresse I²C 0x48 et affiche sa réponse.
// B86-CIRCUIT: i2c

void setup() {
  Serial.begin(115200);
  Wire.begin(8,9);
  Wire.beginTransmission(0x49);
  Wire.write(0);
  int resultat=Wire.endTransmission();
  if(resultat==0) {
    Wire.requestFrom(0x48,1);
    if(Wire.available()>0) {
      Serial.println(Wire.read());
    }
  }
}

void loop() {

}

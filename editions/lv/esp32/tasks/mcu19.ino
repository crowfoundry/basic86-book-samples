// B86-PARTS: sensor
// TODO: Nolasi I²C sensora adresē 0x48 nulles reģistru un izdrukā noklusēto vērtību 25. Pirms baita izmantošanas pārbaudi, vai sensors atbildēja.
// B86-CIRCUIT: i2c

void setup() {
  Serial.begin(115200);
  Wire.begin(8,9);
  Wire.beginTransmission(0x49);
  Wire.write(0);
  int statuss=Wire.endTransmission();
  if(statuss==0) {
    Wire.requestFrom(0x48,1);
    if(Wire.available()>0) {
      Serial.println(Wire.read());
    }
  }
}

void loop() {

}

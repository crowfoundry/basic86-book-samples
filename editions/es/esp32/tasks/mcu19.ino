// B86-PARTS: sensor
// TODO: Lee el registro cero del sensor alimentado en la dirección I²C 0x48 y muestra su respuesta.
// B86-CIRCUIT: i2c

void setup() {
  Serial.begin(115200);
  Wire.begin(8,9);
  Wire.beginTransmission(0x49);
  Wire.write(0);
  int resultado=Wire.endTransmission();
  if(resultado==0) {
    Wire.requestFrom(0x48,1);
    if(Wire.available()>0) {
      Serial.println(Wire.read());
    }
  }
}

void loop() {

}

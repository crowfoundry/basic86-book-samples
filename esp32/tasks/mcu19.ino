// B86-PARTS: sensor
// TODO: Read register zero from the sensor at I2C address 0x48 and print its default value, 25. Check that the device answered before using the byte.
// B86-CIRCUIT: i2c

void setup() {
  Serial.begin(115200);
  Wire.begin(8,9);
  Wire.beginTransmission(0x49);
  Wire.write(0);
  int status=Wire.endTransmission();
  if(status==0) {
    Wire.requestFrom(0x48,1);
    if(Wire.available()>0) {
      Serial.println(Wire.read());
    }
  }
}

void loop() {

}

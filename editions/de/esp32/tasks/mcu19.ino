// B86-PARTS: sensor
// TODO: Lies Register null des I²C-Sensors an 0x48 und gib den Standardwert 25 aus. Prüfe vor Verwendung des Bytes, ob das Gerät geantwortet hat.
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

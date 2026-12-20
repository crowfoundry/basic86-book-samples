// B86-PARTS: sensor
// TODO: Läs register noll hos I²C-sensorn på 0x48 och skriv standardvärdet 25. Kontrollera att enheten svarade innan byten används.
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

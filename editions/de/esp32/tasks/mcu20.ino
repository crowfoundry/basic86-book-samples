// B86-PARTS: spi
// TODO: Sende 0xA5 an das SPI-Gerät, während GPIO10 es mit LOW auswählt. Ende mit GPIO10 HIGH; die Spur muss den übertragenen Wert 165 zeigen.
// B86-CIRCUIT: spi

void setup() {
  pinMode(10,OUTPUT);
  digitalWrite(10,HIGH);
  SPI.begin(12,13,11,10);
  SPI.beginTransaction(
    SPISettings(1000000,MSBFIRST,SPI_MODE0));
  digitalWrite(10,LOW);
  SPI.transfer(0);
  digitalWrite(10,HIGH);
  SPI.endTransaction();
}

void loop() {

}

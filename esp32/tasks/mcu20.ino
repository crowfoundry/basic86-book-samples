// B86-PARTS: spi
// TODO: Send byte 0xA5 to the SPI peripheral while GPIO10 selects it LOW. Finish with GPIO10 HIGH. The trace should show transmitted value 165.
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

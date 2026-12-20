// B86-PARTS: spi
// TODO: Nosūti SPI ierīcei 0xA5, kamēr GPIO10 ir LOW. Beigās GPIO10 jābūt HIGH. Pārraides baits ir 165, sadaļā SPI tas redzams kā a5.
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

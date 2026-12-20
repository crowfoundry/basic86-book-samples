// B86-PARTS: spi
// TODO: Skicka 0xA5 till SPI-enheten medan GPIO10 väljer den med LOW. Avsluta med GPIO10 HIGH; loggen ska visa det skickade värdet 165.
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

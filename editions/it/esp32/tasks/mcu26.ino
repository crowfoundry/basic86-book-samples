// B86-PARTS: lamp,button,pot,sensor,display
// TODO: Mostra la misura del sensore nella barra superiore dell’OLED e la soglia della manopola sotto. Accendi la lampada quando la misura raggiunge la soglia oppure il pulsante è premuto. Mantieni reattivi i comandi mentre il display si aggiorna ogni 100 millisecondi.
// B86-CIRCUIT: instrument
unsigned long campionati=0;
int lettura=0;
int soglia=0;
int sensore=0;
void disegna_barra(int pagina,int larghezza) {
  Wire.beginTransmission(0x3C);
  Wire.write(0);Wire.write(0xB0+pagina);
  Wire.write(0);Wire.write(0x12);
  Wire.endTransmission();
  Wire.beginTransmission(0x3C);
  Wire.write(0x40);
  for(int colonna=0;colonna<64;colonna=colonna+1) {
    Wire.write(colonna<larghezza ? 0x7E : 0);
  }
  Wire.endTransmission();
}

void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
  Serial.begin(115200);
  Wire.begin(8,9);
}

void loop() {
  unsigned long adesso=millis();
  if(adesso-campionati>=100) {
    campionati=adesso;
    lettura=0;
    soglia=lettura*100/4095;
    Wire.beginTransmission(0x48);
    Wire.write(0);
    Wire.endTransmission();
    Wire.requestFrom(0x48,1);
    sensore=Wire.read();
    Serial.println(lettura);
    disegna_barra(2,sensore*64/100);
    disegna_barra(4,lettura*64/4095);
  }
  bool premuto=digitalRead(5)==LOW;
  digitalWrite(4,premuto || sensore>=soglia);
  delay(1);
}

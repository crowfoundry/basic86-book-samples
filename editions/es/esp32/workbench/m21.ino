// B86-PARTS: lamp,button,pot,sensor,display
// B86-CIRCUIT: instrument
unsigned long muestreado=0;
int lectura=0;
int umbral=0;
int sensor=0;
void dibujar_barra(int pagina,int ancho) {
  Wire.beginTransmission(0x3C);
  Wire.write(0);Wire.write(0xB0+pagina);
  Wire.write(0);Wire.write(0x12);
  Wire.endTransmission();
  Wire.beginTransmission(0x3C);
  Wire.write(0x40);
  for(int columna=0;columna<64;columna=columna+1) {
    Wire.write(columna<ancho ? 0x7E : 0);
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
  unsigned long ahora=millis();
  if(ahora-muestreado>=100) {
    muestreado=ahora;
    lectura=analogRead(1);
    umbral=lectura*100/4095;
    Wire.beginTransmission(0x48);
    Wire.write(0);
    Wire.endTransmission();
    Wire.requestFrom(0x48,1);
    sensor=Wire.read();
    Serial.println(lectura);
    dibujar_barra(2,sensor*64/100);
    dibujar_barra(4,lectura*64/4095);
  }
  bool pulsado=digitalRead(5)==LOW;
  digitalWrite(4,pulsado || sensor>=umbral);
  delay(1);
}

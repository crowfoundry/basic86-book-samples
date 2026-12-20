// B86-PARTS: lamp
// TODO: Reconoce los caracteres de orden suministrados sin tratar los finales de línea como órdenes.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4,OUTPUT);
  Serial.begin(115200);
}

void loop() {
  if (Serial.available()>0) {
    int caracter=Serial.read();
    if(caracter=='2') digitalWrite(4,HIGH);
    if(caracter=='0') digitalWrite(4,LOW);
  }
  delay(1);
}

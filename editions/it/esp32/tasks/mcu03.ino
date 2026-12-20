// B86-PARTS:
// TODO: Fai apparire 1, 2, 3 e i numeri successivi sul monitor seriale. Aumenta il contatore una volta per giro di loop e mantieni il valore per il giro seguente.
// B86-CIRCUIT: basic
int lampeggi = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  lampeggi = lampeggi;
  Serial.println(lampeggi);
  delay(100);
}

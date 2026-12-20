// B86-PARTS: lamp,pot
// TODO: Lee el potenciómetro de GPIO1 y enciende GPIO4 cuando la lectura sea menor que 1800.
// B86-CIRCUIT: instrument

void setup() {
  pinMode(4,OUTPUT);
}

void loop() {
  int bruto=analogRead(1);
  digitalWrite(4,bruto>1800);
  delay(10);
}

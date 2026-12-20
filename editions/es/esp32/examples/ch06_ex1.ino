// B86-PARTS:
// B86-CIRCUIT: basic
int bruto = 375;

void setup() {
  Serial.begin(115200);
  int porcentaje = bruto * 100 / 1000;
  Serial.println(bruto);
  Serial.println(porcentaje);
}

void loop() {
}

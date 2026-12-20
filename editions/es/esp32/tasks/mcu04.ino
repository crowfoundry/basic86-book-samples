// B86-PARTS:
// TODO: Calcula el porcentaje entero de 375 en una escala de 0 a 1000.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  int bruto = 375;
  Serial.println(bruto / 1000 * 100);
}

void loop() {

}

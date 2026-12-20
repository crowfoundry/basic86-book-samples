// B86-PARTS:
// TODO: Valida el ajuste leído, comprueba el resultado de guardarlo y recupéralo después del reinicio.
// B86-CIRCUIT: basic
int arranques=0;
void setup() {
  Serial.begin(115200);
  int cargado=preferencesGet("level",40);
  if(cargado<0 || cargado>100) cargado=40;
  Serial.println(cargado);
  if(preferencesPut("level",50)) {
    Serial.println("Guardado");
  } else {
    Serial.println("Error al guardar");
  }
  arranques=arranques+1;
}

void loop() {

}

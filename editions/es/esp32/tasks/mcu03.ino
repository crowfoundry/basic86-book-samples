// B86-PARTS:
// TODO: Haz que el monitor serie muestre 1, 2, 3 y siga contando. Aumenta el contador una vez por vuelta de loop y conserva su valor para la siguiente.
// B86-CIRCUIT: basic
int destellos = 0;
void setup() {
  Serial.begin(115200);
}

void loop() {
  destellos = destellos;
  Serial.println(destellos);
  delay(100);
}

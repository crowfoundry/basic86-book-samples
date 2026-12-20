// B86-PARTS: lamp
// B86-CIRCUIT: basic
const int broche_lampe = 4;
const int intervalle_ms = 200;
int clignotements = 0;

void setup() {
  pinMode(broche_lampe, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  digitalWrite(broche_lampe, HIGH);
  delay(intervalle_ms);
  digitalWrite(broche_lampe, LOW);
  delay(intervalle_ms);
  clignotements = clignotements + 1;
  Serial.println(clignotements);
}

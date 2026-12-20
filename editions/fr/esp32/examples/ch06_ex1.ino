// B86-PARTS:
// B86-CIRCUIT: basic
int brut = 375;

void setup() {
  Serial.begin(115200);
  int pourcentage = brut * 100 / 1000;
  Serial.println(brut);
  Serial.println(pourcentage);
}

void loop() {
}

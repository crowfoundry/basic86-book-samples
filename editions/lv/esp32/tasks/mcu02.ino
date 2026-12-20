// B86-PARTS: lamp
// TODO: Programmas sākumā tieši vienreiz izdrukā Sveicināti un atstāj diodi ieslēgtu. Sveiciens nedrīkst atkārtoties funkcijā loop.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4, OUTPUT);
  Serial.begin(115200);
  // TODO
  digitalWrite(4, HIGH);
}

void loop() {

}

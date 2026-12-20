// B86-PARTS: lamp
// TODO: Izsauc impulsa palīgfunkciju ar 20 un pēc tam ar 40 milisekundēm. Pēc īsā un garākā impulsa lampiņa paliek izslēgta.
// B86-CIRCUIT: basic
void impulss(int ms) {
  digitalWrite(4,HIGH);
  delay(ms);
  digitalWrite(4,LOW);
  delay(ms);
}
void setup() {
  pinMode(4,OUTPUT);
  impulss(20);
  // TODO
}

void loop() {

}

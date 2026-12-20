// B86-PARTS:
// TODO: Beräkna förfluten tid även när timern utan tecken slår om till noll. De givna tiderna ligger 36 millisekunder isär; skriv 36.
// B86-CIRCUIT: basic

void setup() {
  Serial.begin(115200);
  unsigned int foregaende=4294967280u;
  unsigned int nu=20u;
  unsigned int forfluten=nu;
  Serial.println(forfluten);
}

void loop() {

}

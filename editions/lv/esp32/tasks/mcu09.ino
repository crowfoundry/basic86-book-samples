// B86-PARTS: lamp
// TODO: Nolasi seriālos simbolus 0 un 1: 0 izslēdz, 1 ieslēdz diodi. Ignorē rindu beigas. Pārbaude sūta 0, rindas beigas, 1, rindas beigas; beigās diodei jādeg.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4,OUTPUT);
  Serial.begin(115200);
}

void loop() {
  if (Serial.available()>0) {
    int rakstzime=Serial.read();
    if(rakstzime=='2') digitalWrite(4,HIGH);
    if(rakstzime=='0') digitalWrite(4,LOW);
  }
  delay(1);
}

// B86-PARTS: lamp
// TODO: Läs serietecknen 0 och 1: 0 släcker och 1 tänder. Ignorera radslut. Testet skickar 0, radslut, 1, radslut; lampan ska vara tänd till slut.
// B86-CIRCUIT: basic

void setup() {
  pinMode(4,OUTPUT);
  Serial.begin(115200);
}

void loop() {
  if (Serial.available()>0) {
    int ch=Serial.read();
    if(ch=='2') digitalWrite(4,HIGH);
    if(ch=='0') digitalWrite(4,LOW);
  }
  delay(1);
}

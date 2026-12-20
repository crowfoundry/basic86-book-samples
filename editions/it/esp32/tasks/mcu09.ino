// B86-PARTS: lamp
// TODO: Leggi un carattere alla volta. Con 1 accendi il LED, con 0 lo spegni. Ignora gli a capo.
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

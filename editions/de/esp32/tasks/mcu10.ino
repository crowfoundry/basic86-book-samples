// B86-PARTS: lamp,button
// TODO: Zähle die Timer-Schritte weiter, während die LED dem Taster folgt. Der Test drückt den Taster; die LED muss an sein und der Timerzähler mindestens fünf erreichen.
// B86-CIRCUIT: basic
unsigned long vorher=0;
int takte=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  unsigned long jetzt=millis();
  if(jetzt-vorher>=100) {
    vorher=jetzt; takte=takte;
  }
  digitalWrite(4,digitalRead(5)==LOW);
  delay(1);
}

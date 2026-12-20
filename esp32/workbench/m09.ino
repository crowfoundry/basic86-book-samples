// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
unsigned long previous=0;
int ticks=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  unsigned long now=millis();
  if(now-previous>=100) {
    previous=now; ticks=ticks+1;
  }
  digitalWrite(4,digitalRead(5)==LOW);
  delay(1);
}

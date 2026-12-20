// B86-PARTS: lamp,button
// B86-CIRCUIT: basic
unsigned long ieprieksejais=0;
int takti=0;
void setup() {
  pinMode(4,OUTPUT);
  pinMode(5,INPUT_PULLUP);
}

void loop() {
  unsigned long tagad=millis();
  if(tagad-ieprieksejais>=100) {
    ieprieksejais=tagad; takti=takti+1;
  }
  digitalWrite(4,digitalRead(5)==LOW);
  delay(1);
}

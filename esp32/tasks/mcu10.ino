// B86-PARTS: lamp,button
// TODO: Keep the timed ticks counter advancing while the LED follows the button. Test presses the button; the LED must be on and ticks must reach at least five.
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
    previous=now; ticks=ticks;
  }
  digitalWrite(4,digitalRead(5)==LOW);
  delay(1);
}
